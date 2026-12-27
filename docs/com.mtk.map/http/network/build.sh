#!/bin/sh
# From the repository root, sh build.sh [--no-graphics] [--no-audio] TOOL NEW_DIRECTORY [tree|test-disk]
set -eu
. "$(dirname "$0")/../../lmx_commander/native/build_options.sh"
# macOS 11 and 12 lack the standalone realpath utility.
if ! command -v realpath >/dev/null; then
    realpath() {
        if [ -d "$1" ]; then (cd "$1" && pwd -P)
        else echo "$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")"; fi
    }
fi
here=$(cd "$(dirname "$0")" && pwd)
tool=$(realpath "$1")
mkdir "$2"
out=$(realpath "$2")
secure=$here/../shared/secure
vault=$secure/vault.lm2
# Faults belong only to the temporary test owner. Keep the production
# executable independent of the test module and its environment.
if [ "${3:-}" = test-disk ]; then
    sed 's/c\.mv_write(/MixFullDisk.call\\write(/' "$vault" > "$out/vault.lm2"
    cat "$secure/tests/full.lm2" >> "$out/vault.lm2"
    vault=$out/vault.lm2
    set -- "$1" "$2" tree
fi
sh "$secure/build.sh" "$tool" "$out/tree" "$here/program.lm2" "$here/tree.lm2" "$here/channel.lm2" "$here/port.lm2" "$here/journal.lm2" "$here/share/policy.lm2" \
    "$secure/guard.lm2" "$secure/registry.lm2" "$secure/shared.lm2" \
    "$vault" "$secure/keys.lm2" "$secure/link.lm2"
if [ "${3:-}" != tree ]; then
    sh "$here/client.sh" "$tool" "$out/client"
    sh "$here/business/build.sh" "$tool" "$out/business"
    sh "$here/../../lmx_commander/native/build.sh" "$tool" "$out/commander"
    cp "$here/../../lmx_commander/layout.lmx" "$out/commander/layout.lmx"
fi
