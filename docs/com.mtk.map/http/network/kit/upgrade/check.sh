#!/bin/sh
# POSIX, from the repository root. Inputs are unpacked kits, never profiles.
set -eu
[ "$#" = 3 ] || { echo 'upgrade/check.sh TOOL OLD_KIT NEW_KIT' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
old=$(cd "$2" && pwd -P)
next=$(cd "$3" && pwd -P)
for kit in "$old" "$next"; do
    launcher=lmx
    if [ "$kit" = "$old" ] && [ ! -x "$old/lmx" ]; then launcher=mix; fi
    for app in "$launcher" tree/lmx client/lmx "pair/$launcher-pair"; do
        [ -x "$kit/$app" ] || { echo "Missing $kit/$app" >&2; exit 2; }
    done
done
[ -x "$next/check/lmx" ] || { echo "Expect a release as NEW_KIT with check/lmx" >&2; exit 2; }
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
work=$(cd "$work" && pwd -P)
lib=lmx-dev/libraries
p=$lib/check/pty
t=docs/com.mtk.map/lmx_commander/native/tests
kit=$(cd "$here/.." && pwd -P)
sh "$p/build.sh" "$1" "$work/check" 'KitUpgrade.start\run()' \
    "$here/upgrade.lm2" "$lib/check/fixtures.lm2" \
    "$kit/kit_check.lm2" "$kit/screens.lm2" "$kit/../pair/meeting.lm2" \
    "$kit/../checks/session.lm2" "$kit/../checks/machine.lm2" \
    "$t/panels.lm2" "$t/live/editor.lm2" "$t/live/invite.lm2" "$p/sdl.lm2" \
    "$lib/check/mcp/mcp_probe.lm2" "$lib/process/live/live.lm2" \
    "$p/terminal_set.lm2" "$p/loopback.lm2" "$p/transcript.lm2"
home="$work/Проверка обновления LMX Commander"
install="$home/installed version"
mkdir -p "$install" "$home/profiles/first editor" "$home/profiles/second editor" "$home/profiles/agents"
cp -R "$old/." "$install"
cp -R "$old" "$home/old"
cp -R "$next" "$home/new"
if [ ! -x "$old/lmx" ]; then
    cp "$old/mix" "$install/lmx"
    cp "$old/mix" "$home/old/lmx"
fi
export CHECK_PAIR="$install/lmx" CHECK_CLIENT="$install/client/lmx" CHECK_WORK="$home"
"$work/check/product/lmx" < "$here/upgrade.jsonl"
