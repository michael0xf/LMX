#!/bin/sh
TMPROOT="${TMPROOT:?set TMPROOT to a folder of your own for the test, e.g. C:/Users/<you>/AppData/Local/Temp}"
# tcc-hand-linux.sh (helper, 28 December 2026): the tcc of the Linux wheel by hand, because the installer's catalogue entry is wrong on Linux too
# (the wheel keeps its files under tccbox-2025.10.27.data/purelib/). A clean copy of the wheel from its primary address (modules.lmx), its SHA-256
# checked against modules.lmx, unpacked with the standard zip module, hello.c compiled and run. Through tools/lmx_dev/room_wsl.sh only.
set -u
X=/tmp/k3-install-test/tcc-hand
OUT=/tmp/k3-install-test/linux-out
URL="https://files.pythonhosted.org/packages/ce/73/1939e31b37bc43e05ef09dfbe6a2297a8bf600c63ad5e7a3c23f9a3137f5/tccbox-2025.10.27-py3-none-manylinux2014_x86_64.whl"
SHA=186668c7ec43b30158c000709766b78e8eed59af7da126841475d6710e35132c
rm -rf "$X"
mkdir -p "$X" || exit 2
curl -sSL -o "$X/tcc.whl" "$URL" || { echo "download exit $?"; exit 2; }
GOT=$(sha256sum "$X/tcc.whl" | cut -c1-64)
if [ "$GOT" = "$SHA" ]; then echo "sha256 matches modules.lmx"; else echo "sha256 DIFFERENT: $GOT"; exit 2; fi
python3 -c "import zipfile; zipfile.ZipFile('$X/tcc.whl').extractall('$X/unpacked')" || { echo "extract failed"; exit 2; }
T="$X/unpacked/tccbox-2025.10.27.data/purelib/tccbox/tcc_dist/bin/tcc"
chmod +x "$T"
echo "version: $("$T" -v 2>&1 | head -n 1)"
"$T" -o "$X/hello_tcc" "$OUT/hello.c" > "$X/compile.out" 2>&1
echo "compile exit $?"
head -n 4 "$X/compile.out"
if [ -x "$X/hello_tcc" ]; then "$X/hello_tcc"; echo "run exit $?"; else echo "no binary to run"; fi
echo "== done"
