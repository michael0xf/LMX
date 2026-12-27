#!/bin/sh
# night224_prep.sh (haiku, 26 Dec 2026): the preparation of the night on kernel 224, once, as the README of night224 says. Run in the room.
set -u
S=/tmp/k3-night224
mkdir -p "$S/scripts" "$S/tool" "$S/root" || exit 2
cp /mnt/c/Nyasha_Planet/LMX/dev/k3-work/astra-1/watch/*.py /mnt/c/Nyasha_Planet/LMX/dev/k3-work/astra-1/watch/gaps.c "$S/scripts/" || exit 2
cp /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/night224/night.py "$S/scripts/night.py" || exit 2
mkdir -p "$S/machines" || exit 2
cp /mnt/c/Nyasha_Planet/LMX/dev/k3-work/astra-1/machines/alignment.tsv "$S/machines/" || exit 2
# Python 3.10 in WSL: hashlib.file_digest (3.11) is replaced in this copy only by the same sha256 over the file's bytes, read in blocks
python3 -B - "$S/scripts/cases.py" <<'PYEOF'
import sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
old = "        return hashlib.file_digest(h, 'sha256').hexdigest()\n"
new = "        digest = hashlib.sha256()\n        for block in iter(lambda: h.read(1 << 20), b''):\n            digest.update(block)\n        return digest.hexdigest()\n"
if t.count(old) == 1:
    open(p, 'w', encoding='utf-8').write(t.replace(old, new))
    print('cases.py: hashlib.file_digest replaced by the same sha256 loop')
else:
    print('cases.py: nothing to replace', t.count(old))
PYEOF
cd /mnt/c/Nyasha_Planet/LMX || exit 2
git -c safe.directory=* archive a705e6c4e src lmx-dev/kernel-3 lmx-dev/libraries tools seed third_party html | tar -x -C "$S/root" || exit 2
cp /tmp/k3-haiku-224-tool/lmx /tmp/k3-haiku-224-tool/lmx.c /tmp/k3-haiku-224-tool/lmx.lmx /tmp/k3-haiku-224-tool/lmx.build "$S/tool/" || exit 2
cd "$S/scripts" || exit 2
gcc -std=c11 -O2 -Wall -Wextra -Werror -fPIC -shared gaps.c -o "$S/gaps.so" || exit 3
echo "gaps.so: $(sha256sum "$S/gaps.so" | cut -c1-12)"
echo "root kernel-3 files: $(find "$S/root/lmx-dev/kernel-3" -type f | wc -l)"
echo "tool: $(sha256sum "$S/tool/lmx" | cut -c1-12) $(cat /tmp/k3-haiku-224-tool/COMMIT 2>/dev/null)"
python3 -B "$S/scripts/night.py" --root "$S/root" --tool "$S/tool/lmx" --gaps "$S/gaps.so" --out "$S/plan-out" --cursor "$S/plan-cursor.json" --plan || exit 4
echo "prep done"
