#!/bin/bash
# SPDX-License-Identifier: AGPL-3.0-or-later
# NetBox Plugins gate (inner; runs inside the capped scope). One NetBox, one DB, several plugins.
# Started by tools/nbgate/job.sh; SOP: Testing a NetBox Plugin on a Build Runner. History below is per revision.
# inner13: basedpyright reads tools/nbgate/stubs. Without them every NetBox attribute is unknown, which hid our own
# errors among thousands (2026-12-20); a baseline seeded without the stubs can't be compared with one seeded with them.
# inner12 (nbgate41): the migration check ran per plugin between suites, so a drift in 25 repos showed only over 40
# minutes of tests. It now runs for every plugin before migrate, and any drift ends the run RED there.
# inner11 (nbgate34): 58133's root pool (pool_10k146gb: the rig, the plugin trees, podman's storage) ran at ~27%
# iowait under other sessions' builds; every manage.py start sat in D state importing from it, makemigrations timed
# out (rc 124) and a killed one held its DB session open, so fs's test could not clone the test DB. The rig is now read
# from NBGATE_RIG (the launcher's copy in /dev/shm) and Postgres keeps its data on a tmpfs.
# inner10 (nbgate33): the crashes inner9 named were redis.exceptions.TimeoutError (repr "network:TimeoutError") in
# bulk API tests: redis-py 8 defaults socket_timeout to 5s, and on a 58133 at load 65 the job's Redis (in the lane's
# capped scope with 4 test workers) stalls past it. Tests now load nbgate_settings, which imports netbox.settings
# and gives the cache client 60s. A rig-only allowance for a loaded runner; prod keeps redis-py's default.
# inner9 (nbgate32): a parallel test worker whose failure Django cannot pickle (a psycopg error holds a lock) kills the
# whole run with MaybeEncodingError and hides the failing test. When a suite's log shows that, the suite runs again
# with --parallel 1 into <module>.serial.log and the gate prints every FAIL/ERROR with its traceback. The run's rc
# stays failed; the serial run only names the failure.
# inner7 (the ratchet rollout to every plugin): NBGATE_FORMAT=1 runs `ruff format` in place on each ratchet plugin's
# tracked .py files before its format check (the [tool.black] 100 -> [tool.ruff] 120 move); the agent reviews and
# commits that diff. ruff format --check and ruff check read only tracked files (an untracked file in a working tree
# is not the plugin's). A plugin whose fast tier fails no longer stops the run: its slow tier runs its tests only and
# the run ends RED, so one bad plugin doesn't cost every other plugin's seed.
# Usage: nbgate_inner3.sh <cores> <run> <mode>:<module>=<source> ...   (PLUGINS order = argument order)
#   mode dep      = loaded only;  test = test --parallel $PARALLEL (both modes: makemigrations --check first)
#   ratchet       = the full ratchet (Code Quality and Testing → Gates and ratchets):
#                   FAST tier, before any database starts: tools/test_ratchet.py, ruff format --check (zero diff),
#                   then ruff check, basedpyright --strict, --verifytypes, vulture and the source scan, judged by
#                   tools/ratchet.py check fast against the repo's .ratchet-baseline.json. A fast-tier failure ends
#                   the gate there (slow tests run only once the fast tier is green at that SHA).
#                   SLOW tier: the suite under coverage, ratchet check slow, ratchet final.
#   source        = a git worktree, or pypi:<spec> (installed --no-deps into the job's own $WORK/site)
set -uo pipefail
serial_rerun() {  # <module>: name the failure a crashed parallel run hid
  grep -q "MaybeEncodingError" "$LOGS/$1.test.log" || return 0
  echo "=== $1: parallel worker crash; serial rerun to name the failure"
  timeout 3600 "$PY" manage.py test "$1" --noinput --keepdb --parallel 1 >"$LOGS/$1.serial.log" 2>&1
  echo "$1 serial rc=$?"
  awk '/^(FAIL|ERROR): /{p=1; n=0} p{print; if (++n>=40 || /^-{20,}$/ && n>1) p=0}' "$LOGS/$1.serial.log" | head -200
  grep -E "^Ran |^OK|^FAILED" "$LOGS/$1.serial.log" | tail -3
}
CORES="${1:?cores}"; RUN="${2:?run}"; shift 2
# Type stubs for NetBox and its libraries (NetBox ships none); only the type checker sees them.
STUBS="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/stubs"
[ -d "$STUBS/netbox-stubs" ] || { echo "FAIL: type stubs missing in $STUBS"; exit 2; }
RIG="${NBGATE_RIG:-/home/jameson/nbharness/rig-9eb454}"
WORK="/var/tmp/nbplugins-$RUN"
# Every plugin's `manage.py test` uses --keepdb: without it each plugin rebuilds the test database
# from every SI 186 migration (about 20 minutes each, nbgate19). Tests run in transactions, so
# one database built once serves every plugin; the containers and WORK go with the run.
# migrate and each test run get 3600s: on a loaded 58133 (load 37 on 32 cores) migrate of the
# whole stack passed 1200s at 88% (nbgate21), against about 15 minutes on 58137.
LOGS="${NBGATE_LOGS:-/var/tmp/nbplugins-$RUN-logs}"  # kept after the run; the job prints its path
PG_PORT="${NBGATE_PG_PORT:?NBGATE_PG_PORT}"
REDIS_PORT="${NBGATE_REDIS_PORT:?NBGATE_REDIS_PORT}"
PG="nbplugins-$RUN-pg"
RD="nbplugins-$RUN-redis"
RUFF_VERSION=0.17.4
BASEDPYRIGHT_VERSION=1.40.2
VULTURE_VERSION=2.16
VULTURE_MIN_CONFIDENCE=80
PYTEST_VERSION=9.2.0
COVERAGE_SPEC="coverage>=7.10,<8"
# inner14: NetBox 4.7 checks each API list test against <app>/tests/query_counts.json, which is recorded by a serial run
# with UPDATE_QUERY_COUNTS=1 (NetBox refuses to record under --parallel). NBGATE_PARALLEL=1 gives that run.
PARALLEL="${NBGATE_PARALLEL:-4}"
# NetBox 4.7 counts any --parallel flag as parallel, --parallel 1 included (nbgate62), so a serial run omits it.
PARALLEL_ARGS=(--parallel "$PARALLEL"); [ "$PARALLEL" = 1 ] && PARALLEL_ARGS=()
# inner15: each NetBox series keeps its own ratchet baseline. NetBox 4.7's test case classes add about ten tests per
# model (nbgate64), so test_count differs by version while every other metric is the same. Production's series (4.6)
# reads .ratchet-baseline.json; another series reads .ratchet-baseline-netbox-<major.minor>.json beside it. A missing
# file seeds, as a first baseline does: check passes and final prints the block to commit.
NB_SERIES=$(sed -n 's/^version: *"\{0,1\}\([0-9]*\.[0-9]*\).*/\1/p' "$RIG/netbox/netbox/release.yaml")
[ -n "$NB_SERIES" ] || { echo "NO_NETBOX_VERSION in $RIG/netbox/netbox/release.yaml"; exit 2; }
BASELINE_NAME=.ratchet-baseline.json; [ "$NB_SERIES" = 4.6 ] || BASELINE_NAME=".ratchet-baseline-netbox-$NB_SERIES.json"
echo "=== NetBox $NB_SERIES: ratchet baseline $BASELINE_NAME"
TBLIB_SPEC="tblib>=3,<4"
export PATH=/home/jameson/.local/bin:$PATH
export PYTHONDONTWRITEBYTECODE=1
export UV_CACHE_DIR="$WORK/uvcache"

cleanup() {
  podman rm -f -v "$PG" "$RD" >/dev/null 2>&1 || true
  # inner8: keep the measures (ruff, basedpyright JSON, verifytypes, vulture output) for diagnosis.
  if [ -d "$WORK/measure" ]; then rm -rf "/var/tmp/$RUN-measure"; cp -a "$WORK/measure" "/var/tmp/$RUN-measure" 2>/dev/null || true; fi
  rm -rf "$WORK" 2>/dev/null || true
}

# measure <dir> <name> <seconds> <cmd...>: the tool's stdout to <name>.out, its exit status to <name>.rc.
measure() {
  local dir="$1" name="$2" seconds="$3" status=0
  shift 3
  timeout -k 15 "$seconds" "$@" >"$dir/$name.out" 2>"$dir/$name.err" || status=$?
  if [ "$status" = 124 ] || [ "$status" = 137 ]; then echo "STEP_TIMEOUT $name after ${seconds}s"; return 10; fi
  echo "$status" >"$dir/$name.rc"
  echo "   $name: exit $status, $(wc -l <"$dir/$name.out") lines"
}

# fast_tier <module> <worktree>: returns 0 only when every fast check passed and no metric regressed.
fast_tier() {
  local m="$1" w="$2" s md
  md="$WORK/measure/$m"
  mkdir -p "$md"; : >"$md/verdicts.jsonl"
  [ -f "$w/tools/ratchet.py" ] || { echo "RATCHET_MISSING $m: no tools/ratchet.py"; return 2; }
  [ -f "$w/$m/py.typed" ] || { echo "RATCHET_NO_PY_TYPED $m/py.typed is missing"; return 2; }
  echo "   ratchet.py md5 $(md5sum <"$w/tools/ratchet.py" | cut -c1-32)"
  if [ "${NBGATE_FORMAT:-0}" = 1 ]; then
    echo "=== $m: fast: ruff format (write, tracked files)"
    (cd "$w" && git -c safe.directory='*' ls-files -z -- '*.py' |
      { mapfile -d '' files; timeout 300 "$WORK/q/bin/ruff" format --no-cache --force-exclude "${files[@]}"; }) \
      >"$LOGS/$m.format-write.log" 2>&1
    tail -1 "$LOGS/$m.format-write.log"; echo "   diff: $(cd "$w" && git -c safe.directory='*' diff --shortstat)"
  fi
  echo "=== $m: fast: tools/test_ratchet.py"
  (cd "$w/tools" && timeout 300 "$WORK/q/bin/python" -m pytest -q -p no:cacheprovider test_ratchet.py) \
    >"$LOGS/$m.test_ratchet.log" 2>&1; s=$?
  tail -2 "$LOGS/$m.test_ratchet.log"; [ $s -eq 0 ] || { echo "FAST_FAIL $m test_ratchet rc=$s"; return 1; }
  echo "=== $m: fast: ruff format --check"
  (cd "$w" && git -c safe.directory='*' ls-files -z -- '*.py' |
    { mapfile -d '' files; timeout 300 "$WORK/q/bin/ruff" format --check --no-cache --force-exclude "${files[@]}"; }) \
    >"$LOGS/$m.format.log" 2>&1; s=$?
  tail -3 "$LOGS/$m.format.log"; [ $s -eq 0 ] || { echo "FAST_FAIL $m ruff format rc=$s"; return 1; }
  echo "=== $m: fast: measures"
  (
    cd "$w" || exit 2
    measure "$md" ruff 300 bash -c "git -c safe.directory='*' ls-files -z -- '*.py' |
      { mapfile -d '' files; '$WORK/q/bin/ruff' check --no-cache --force-exclude --output-format json \"\${files[@]}\"; }" || exit $?
    measure "$md" basedpyright 900 env PYTHONPATH="$STUBS:$PYTHONPATH" "$WORK/q/bin/basedpyright" \
      --pythonpath "$PY" --outputjson || exit $?
    measure "$md" verifytypes 900 env PYTHONPATH="$STUBS:$PYTHONPATH" "$WORK/q/bin/basedpyright" \
      --pythonpath "$PY" --verifytypes "$m" \
      --ignoreexternal --outputjson || exit $?
    measure "$md" vulture 300 bash -c "git -c safe.directory='*' ls-files -z -- '*.py' ':!$m/migrations/*' |
      { mapfile -d '' files; '$WORK/q/bin/vulture' --min-confidence $VULTURE_MIN_CONFIDENCE \"\${files[@]}\"; }" || exit $?
    timeout 120 python3 -I tools/ratchet.py scan . "$m" "$md/scan.json" || exit 5
  ) || { s=$?; echo "FAST_FAIL $m measures rc=$s"; return 1; }
  echo "=== $m: fast: ratchet check fast"
  timeout 120 python3 -I "$w/tools/ratchet.py" check fast "$md" "$w/$BASELINE_NAME" "$md/verdicts.jsonl"; s=$?
  [ $s -eq 0 ] || { echo "FAST_FAIL $m ratchet rc=$s"; return 1; }
}

main() {
  trap 'echo "TERM: cleaning up"; cleanup; exit 143' TERM INT
  # Any exit, including a crash under set -u, removes the containers and $WORK, so a re-run starts clean.
  trap cleanup EXIT
  # $WORK is this run's own directory: clear anything an earlier crashed run of the same name left.
  rm -rf "$WORK"
  local mods=() wts=() modes=() pips=() pair rest
  for pair in "$@"; do modes+=("${pair%%:*}"); rest="${pair#*:}"; mods+=("${rest%%=*}"); wts+=("${rest#*=}"); done
  echo "=== start $(date -u +%FT%TZ) on $(hostname) run=$RUN"
  local i; for i in "${!mods[@]}"; do
    case "${wts[$i]}" in
      pypi:*) pips+=("${wts[$i]#pypi:}"); echo "plugin ${mods[$i]} mode=${modes[$i]} ${wts[$i]}" ;;
      *) echo "plugin ${mods[$i]} mode=${modes[$i]} sha=$(git -C "${wts[$i]}" rev-parse HEAD) wt=${wts[$i]}" ;;
    esac
  done
  local lib; for lib in ${NBGATE_LIBS:-} "$TBLIB_SPEC" "$COVERAGE_SPEC"; do pips+=("$lib"); echo "lib $lib"; done
  local cg; cg=$(cut -d: -f3 /proc/self/cgroup)
  echo "rig: $RIG"
  echo "memory cap: $(cat /sys/fs/cgroup$cg/memory.max) swap.max=$(cat /sys/fs/cgroup$cg/memory.swap.max) cgroup=$cg"
  echo "cpus: $(taskset -pc $$ | sed 's/.*: //') (lane cores $CORES)"
  echo "nice: $(ps -o ni= -p $$ | tr -d ' ')  ionice: $(ionice -p $$)"

  local p; for p in $PG_PORT $REDIS_PORT; do
    if ss -ltn | grep -q ":$p "; then echo "FAIL: port $p in use"; return 2; fi
  done
  mkdir -p "$WORK/conf" "$WORK/site" "$LOGS"
  echo "=== pypi deps: ${pips[*]}"
  if ! timeout 300 uv pip install --python "$RIG/venv/bin/python" --no-deps --target "$WORK/site" "${pips[@]}" >"$LOGS/pypi.log" 2>&1; then
    tail -5 "$LOGS/pypi.log"; echo "FAIL: pypi deps"; cleanup; return 4
  fi
  tail -2 "$LOGS/pypi.log"

  local paths=("$WORK/conf" "$WORK/site" "$RIG/netbox/netbox") w; for w in "${wts[@]}"; do case "$w" in pypi:*) ;; *) paths+=("$w") ;; esac; done
  export PYTHONPATH="$(IFS=:; echo "${paths[*]}")"
  PY="$RIG/venv/bin/python"
  local rc=0 s

  # ---- FAST tier: every ratchet-mode plugin, before any database starts ----------------------------------------
  local any_ratchet=0; for i in "${!mods[@]}"; do [ "${modes[$i]}" = ratchet ] && any_ratchet=1; done
  if [ $any_ratchet -eq 1 ]; then
    echo "=== quality tools: ruff $RUFF_VERSION basedpyright $BASEDPYRIGHT_VERSION vulture $VULTURE_VERSION pytest $PYTEST_VERSION"
    if ! { timeout 120 uv venv -q --python 3.13 "$WORK/q" && timeout 600 uv pip install -q --python "$WORK/q/bin/python" \
        "ruff==$RUFF_VERSION" "basedpyright==$BASEDPYRIGHT_VERSION" "vulture==$VULTURE_VERSION" "pytest==$PYTEST_VERSION"; } \
        >"$LOGS/quality-tools.log" 2>&1; then
      tail -5 "$LOGS/quality-tools.log"; echo "FAIL: quality tools"; cleanup; return 4
    fi
    for i in "${!mods[@]}"; do
      [ "${modes[$i]}" = ratchet ] || continue
      fast_tier "${mods[$i]}" "${wts[$i]}"; s=$?
      echo "${mods[$i]} fast rc=$s"
      if [ $s -ne 0 ]; then rc=1; modes[$i]=test; echo "${mods[$i]}: fast tier RED; its slow tier runs the tests only"; fi
    done
  fi

  # ---- SLOW tier -------------------------------------------------------------------------------------------------
  podman run -d --name "$PG" --cgroups=disabled --network host --tmpfs /var/lib/postgresql/data:rw,size=6g \
    -e POSTGRES_USER=netbox -e POSTGRES_PASSWORD=nbtest-only -e POSTGRES_DB=netbox \
    docker.io/library/postgres:17 -c listen_addresses=127.0.0.1 -c port=$PG_PORT >/dev/null
  podman run -d --name "$RD" --cgroups=disabled --network host \
    docker.io/library/redis:7-alpine redis-server --bind 127.0.0.1 --port $REDIS_PORT --save "" >/dev/null
  local c pid; for c in "$PG" "$RD"; do
    pid=$(podman inspect -f '{{.State.Pid}}' "$c")
    if grep -qx "$pid" "/sys/fs/cgroup$cg/cgroup.procs"; then echo "in scope: $c pid $pid"; else echo "WARN: $c pid $pid not in scope procs"; fi
  done
  # initdb's temporary server listens on no TCP port, so a TCP pg_isready answers only the final one.
  local t0=$SECONDS ok=0
  while [ $((SECONDS - t0)) -lt 600 ]; do
    if podman exec "$PG" pg_isready -q -h 127.0.0.1 -p $PG_PORT 2>/dev/null; then ok=1; break; fi
    [ "$(podman inspect -f '{{.State.Running}}' "$PG" 2>/dev/null)" = true ] || break
    sleep 3
  done
  echo "postgres ready=$ok after $((SECONDS - t0))s"
  if [ $ok -ne 1 ]; then
    echo "FAIL: postgres not ready"; podman logs --tail 40 "$PG" 2>&1 | tee "$LOGS/postgres.log"; cleanup; return 3
  fi

  local plist; plist=$(printf '"%s", ' "${mods[@]}")
  cat > "$WORK/conf/nbplugins_nbconf.py" <<EOF
ALLOWED_HOSTS = ["*"]
DATABASES = {"default": {"NAME": "netbox", "USER": "netbox", "PASSWORD": "nbtest-only", "HOST": "127.0.0.1", "PORT": "$PG_PORT", "CONN_MAX_AGE": 0}}
REDIS = {
    "tasks": {"HOST": "127.0.0.1", "PORT": $REDIS_PORT, "PASSWORD": "", "DATABASE": 0, "SSL": False},
    "caching": {"HOST": "127.0.0.1", "PORT": $REDIS_PORT, "PASSWORD": "", "DATABASE": 1, "SSL": False},
}
SECRET_KEY = "nbplugins-test-only-secret-key-0123456789abcdefghijklmnopqrstuvwxyz"
API_TOKEN_PEPPERS = {1: "nbplugins-test-only-pepper-0123456789abcdefghijklmnopqrstuvwxyz"}
DEVELOPER = True
PLUGINS = [$plist]
EOF
  cat > "$WORK/conf/nbgate_settings.py" <<'EOF'
# nbgate only: netbox.settings with a cache socket timeout that survives a loaded runner (inner10).
from netbox.settings import *  # noqa: F403

CACHES["default"]["OPTIONS"]["SOCKET_TIMEOUT"] = 60  # noqa: F405
CACHES["default"]["OPTIONS"]["SOCKET_CONNECT_TIMEOUT"] = 60  # noqa: F405
EOF
  export DJANGO_SETTINGS_MODULE=nbgate_settings
  export NETBOX_CONFIGURATION=nbplugins_nbconf
  cd "$RIG/netbox/netbox"

  # Migration drift, every plugin, before migrate: one cheap check that ends the run ahead of the suites.
  local drift=0
  for i in "${!mods[@]}"; do
    [ "${modes[$i]}" = dep ] && continue
    local dm="${mods[$i]}"
    timeout 300 "$PY" manage.py makemigrations "$dm" --check --dry-run >"$LOGS/$dm.makemigrations.log" 2>&1; s=$?
    echo "$dm makemigrations rc=$s"
    [ $s -eq 0 ] || { drift=1; grep -vE "^\s*$|W004|^System check|^WARNINGS" "$LOGS/$dm.makemigrations.log" | tail -12; }
  done
  if [ $drift -ne 0 ]; then
    echo "MIGRATION_DRIFT: stopping before migrate and the suites"
    cleanup
    echo "=== RESULT: RED $(date -u +%FT%TZ)"
    return 1
  fi

  echo "=== migrate"; timeout 3600 "$PY" manage.py migrate --no-input >"$LOGS/migrate.log" 2>&1; s=$?
  tail -3 "$LOGS/migrate.log"; echo "migrate rc=$s"
  if [ $s -ne 0 ]; then rc=1; else
    for i in "${!mods[@]}"; do
      local m="${mods[$i]}" w="${wts[$i]}" md="$WORK/measure/${mods[$i]}"
      [ "${modes[$i]}" = dep ] && continue
      if [ "${modes[$i]}" = ratchet ]; then
        echo "=== $m: test under coverage"
        export COVERAGE_FILE="$md/.coverage"
        timeout 3600 "$PY" -m coverage run --rcfile="$w/pyproject.toml" manage.py test "$m" --noinput --keepdb "${PARALLEL_ARGS[@]}" \
          >"$LOGS/$m.test.log" 2>&1; s=$?
        cp "$LOGS/$m.test.log" "$md/tests.out"; echo "$s" >"$md/tests.rc"
        grep -E "^Ran |^OK|^FAILED|^ERROR:|^FAIL:" "$LOGS/$m.test.log" | tail -20; echo "$m test rc=$s"; [ $s -eq 0 ] || rc=1
        [ $s -eq 0 ] || serial_rerun "$m"
        # inner14 (batch 2, NetBox 4.6 and 4.7): coverage is the union of both NetBox versions. The 4.7 run keeps
        # each plugin's raw data (NBGATE_COVERAGE_KEEP); the 4.6 run adds it before combining (NBGATE_COVERAGE_ADD),
        # so a version branch counts once either NetBox runs it. Both read the plugin from the same path.
        if [ -n "${NBGATE_COVERAGE_KEEP:-}" ]; then
          mkdir -p "$NBGATE_COVERAGE_KEEP/$m" && cp "$md"/.coverage.* "$NBGATE_COVERAGE_KEEP/$m/" \
            && echo "   coverage kept: $(ls "$NBGATE_COVERAGE_KEEP/$m" | wc -l) files in $NBGATE_COVERAGE_KEEP/$m"
        fi
        if [ -n "${NBGATE_COVERAGE_ADD:-}" ]; then
          local f n=0
          for f in "$NBGATE_COVERAGE_ADD/$m"/.coverage.*; do
            [ -f "$f" ] || continue; cp "$f" "$md/.coverage.added.$(basename "$f" | cut -d. -f3-)"; n=$((n + 1))
          done
          echo "   coverage added from $NBGATE_COVERAGE_ADD/$m: $n files"
          [ $n -gt 0 ] || { echo "COVERAGE_ADD_MISSING $m"; rc=1; }
        fi
        { timeout 300 "$PY" -m coverage combine --rcfile="$w/pyproject.toml" -q \
          && timeout 300 "$PY" -m coverage json --rcfile="$w/pyproject.toml" -o "$md/coverage.out"; } \
          >"$LOGS/$m.coverage.log" 2>&1; echo "$?" >"$md/coverage.rc"
        echo "   coverage rc=$(cat "$md/coverage.rc")"; unset COVERAGE_FILE
        echo "=== $m: ratchet check slow"
        timeout 120 python3 -I "$w/tools/ratchet.py" check slow "$md" "$w/$BASELINE_NAME" "$md/verdicts.jsonl"; s=$?
        [ $s -eq 0 ] || rc=1
        echo "=== $m: ratchet final"
        timeout 120 python3 -I "$w/tools/ratchet.py" final "$md/verdicts.jsonl" "$w/$BASELINE_NAME"; s=$?
        echo "$m ratchet final rc=$s"; [ $s -eq 0 ] || rc=1
      else
        echo "=== $m: test"; timeout 3600 "$PY" manage.py test "$m" --noinput --keepdb "${PARALLEL_ARGS[@]}" >"$LOGS/$m.test.log" 2>&1; s=$?
        grep -E "^Ran |^OK|^FAILED|^ERROR:|^FAIL:" "$LOGS/$m.test.log" | tail -20; echo "$m test rc=$s"; [ $s -eq 0 ] || rc=1
        [ $s -eq 0 ] || serial_rerun "$m"
      fi
    done
  fi
  echo "peak memory: $(cat /sys/fs/cgroup$cg/memory.peak 2>/dev/null || echo n/a)"
  cleanup
  echo "=== RESULT: $([ $rc -eq 0 ] && echo GREEN || echo RED) $(date -u +%FT%TZ)"
  return $rc
}
main "$@"
