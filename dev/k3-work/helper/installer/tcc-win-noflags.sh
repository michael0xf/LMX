#!/bin/sh
# tcc-win-noflags.sh (helper, 28 December 2026): the Windows wheel of tcc, checked by the SHA-256 that modules.lmx gives, unpacked with the project's
# Python; then tcc.exe builds hello.c with NO flags and the program runs.
# Usage: sh tcc-win-noflags.sh WHEEL WORKDIR PYTHON
#   WHEEL   tccbox-2025.10.27-py3-none-win_amd64.whl (from the --from folder or the download)
#   WORKDIR an empty place of ours; it is removed and made again
#   PYTHON  the project's Python, e.g. .venv/lmx-dev/Scripts/python.exe
set -u
WHEEL=${1:?wheel path}
WORK=${2:?work folder}
PY=${3:?python}
WANT=e7e0265af90b681d45cb2412da1d753c7f4f80fdf8e727167d5b6e68715f9f34
HERE=$(cd "$(dirname "$0")" && pwd)
echo "== wheel: $(basename "$WHEEL")"
GOT=$(sha256sum "$WHEEL" | cut -c1-64)
if [ "$GOT" = "$WANT" ]; then echo "sha256 matches modules.lmx"; else echo "sha256 DIFFERS: $GOT"; exit 2; fi
rm -rf "$WORK"
mkdir -p "$WORK" || exit 2
"$PY" -I -c "import sys,zipfile; z=zipfile.ZipFile(sys.argv[1]); z.extractall(sys.argv[2]); print('entries', len(z.namelist()))" "$WHEEL" "$WORK" || exit 2
TC=$WORK/tccbox-2025.10.27.data/purelib/tccbox/tcc_dist/tcc.exe
if [ ! -f "$TC" ]; then echo "no tcc.exe at $TC"; exit 2; fi
echo "== tcc.exe at: tccbox-2025.10.27.data/purelib/tccbox/tcc_dist/tcc.exe"
echo "== version"
"$TC" -v
echo "exit $?"
cp "$HERE/hello.c" "$WORK/hello.c" || exit 2
cd "$WORK" || exit 2
echo "== build with no flags: tcc.exe hello.c -o hello.exe"
"$TC" hello.c -o hello.exe
echo "exit $?"
echo "== run hello.exe"
./hello.exe
echo "exit $?"
echo "== done"
