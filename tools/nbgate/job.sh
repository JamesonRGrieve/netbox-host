#!/bin/bash
# SPDX-License-Identifier: AGPL-3.0-or-later
# NetBox Plugins gate (outer), for a build runner lane Chief of Staff grants.
# Usage: bash tools/nbgate/job.sh <lane> <memory_max> <pg_port> <redis_port> <run> <manifest>
#   Start it detached:  setsid -f bash -c "bash .../job.sh 1 8G 39420 39421 nbgateN .../x.manifest; echo rc=\$?" \
#                         > /var/tmp/nbgateN.log 2>&1 < /dev/null
# The whole run shares one cap: <run>.slice gets MemoryMax=<memory_max> and no swap, and inner.sh runs in it. A
# wrapper that starts job.sh in a scope of its own uses --slice=<run>.slice too, never its own MemoryMax: two
# scopes each capped at the grant add up to twice it (nbgate77, 2026-12-23; Build Runner Budget, "One grant,
# one cap").
# The manifest lists one plugin per line, in PLUGINS order: <mode> <module> <source>, where mode is dep (loaded
# only), test (makemigrations --check + tests) or ratchet (the full ratchet), and source is <repo>@<sha7> (a repo
# under $SRC; the job refuses to start unless its HEAD is that SHA and its tree is clean) or pypi:<spec>.
# The rig (venv + NetBox, ~560 MB) is copied to /dev/shm outside the memory cap and removed on exit: on a loaded
# runner every manage.py start otherwise sits in D state importing from the root pool (nbgate34, 2026-12-16).
# Postgres keeps its data on a tmpfs inside the cap, so give the whole SI 186 stack 8G (nbgate35 peaked at 1.97 GiB).
# SOP: Zephyrex SOP → Testing a NetBox Plugin on a Build Runner.
set -euo pipefail
LANE="${1:?lane}"; MEM="${2:?memory max}"; export NBGATE_PG_PORT="${3:?pg port}" NBGATE_REDIS_PORT="${4:?redis port}"
RUN="${5:?run name}"; MANIFEST="${6:?manifest}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="${NBGATE_SRC:-/home/jameson/Source}"
RIG="${NBGATE_RIG_SOURCE:-/home/jameson/nbharness/rig-9eb454}"
export NBGATE_LOGS="${NBGATE_LOGS:-/var/tmp/nbplugins-$RUN-logs}"
export NBGATE_LIBS="${NBGATE_LIBS:-dnspython}" NBGATE_FORMAT="${NBGATE_FORMAT:-1}"

args=()
while read -r mode module source; do
  case "$mode" in ''|'#'*) continue ;; dep|test|ratchet) ;; *) echo "manifest: bad mode $mode"; exit 2 ;; esac
  case "$source" in
    pypi:*) args+=("$mode:$module=$source") ;;
    *@*)
      repo="${source%@*}" sha="${source#*@}"
      [ "$(git -C "$SRC/$repo" rev-parse --short=7 HEAD)" = "$sha" ] || { echo "$repo HEAD is not $sha"; exit 2; }
      [ -z "$(git -C "$SRC/$repo" status --porcelain --untracked-files=no)" ] || { echo "$repo tree is dirty"; exit 2; }
      args+=("$mode:$module=$SRC/$repo") ;;
    *) echo "manifest: bad source $source"; exit 2 ;;
  esac
done < "$MANIFEST"
[ "${#args[@]}" -gt 0 ] || { echo "manifest: no plugins"; exit 2; }

C=$(/home/jameson/Source/builder-tooling/bin/lane-cores "$LANE")
SHMRIG="/dev/shm/$RUN-rig"
rm -rf "$SHMRIG"; mkdir -p "$SHMRIG"
trap 'rm -rf "$SHMRIG"' EXIT
cp -a "$RIG/venv" "$RIG/netbox" "$SHMRIG/"
echo "rig copied to $SHMRIG: $(du -sh "$SHMRIG" | cut -f1); logs in $NBGATE_LOGS"
export NBGATE_RIG="$SHMRIG"
systemctl --user set-property "$RUN.slice" MemoryMax="$MEM" MemorySwapMax=0
systemd-run --user --scope --quiet --slice="$RUN.slice" \
  taskset -a -c "$C" nice -n 19 ionice -c3 bash "$HERE/inner.sh" "$C" "$RUN" "${args[@]}"
