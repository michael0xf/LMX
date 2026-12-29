#!/bin/sh
# seed224.sh (haiku, 27 December 2026): the night's tool folder (/tmp/k3-night224/tool) holds a C of sha 1b1bc0b3, which is not the committed
# seed of commit a705e6c4e (cdef1691, the same seed as 677f60eed). The memory self-check (BYTES) compares the translator with those files, and
# the plain tool gives the same bytes as the MemorySanitizer build, so the BYTES is the tool folder against the root, not a sanitizer effect.
# This runs tools/build_from_seed.sh on the night's root: the committed seed builds the tool (generation 1), the root sources make generation 2,
# generation 2 makes generation 3, and the check exits 0 only when the committed seed reproduces itself on this root. The products stay in
# /tmp/k3-night224/seed-build (generation 2 is the tool the night should use). Run in the room:
#   ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
set -u
R=/tmp/k3-night224/root
O=/tmp/k3-night224/seed-build
L=/tmp/k3-night224
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root
mkdir -p "$L/shims" || exit 2
printf '#!/bin/sh\nexec %s/usr/bin/tcc -B%s/usr/lib/x86_64-linux-gnu/tcc "$@"\n' "$TCC" "$TCC" > "$L/shims/cc" && chmod +x "$L/shims/cc" || exit 2
CC=$L/shims/cc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
export CC ATOMIC
rm -rf "$O"
cd "$R" || exit 2
echo "seed224 start $(date '+%H:%M:%S')"
sh tools/build_from_seed.sh seed/linux src "$O" > "$L/seed-build.log" 2>&1
echo "build_from_seed exit $? at $(date '+%H:%M:%S') (0 = the committed seed reproduces itself on this root)"
tail -n 12 "$L/seed-build.log" | cut -c1-220
echo "seed224 done $(date '+%H:%M:%S')"
