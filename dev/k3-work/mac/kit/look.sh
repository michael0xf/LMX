# sh look.sh <tool> <kit work folder of run.sh> <out, not there yet>: the TEST build of the window put into a copy of the kit, then look.py
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 2
tool=$1; mix=$2; out=$3
# NATIVE: a copy of lmx_commander/native whose test driver can save the window (`shot`); the tree's own else
NATIVE=${NATIVE:-docs/com.mtk.map/lmx_commander/native}
mkdir "$out" || exit 2
cp -R "$mix/kit" "$out/kit" || exit 2
mkdir "$out/test" || exit 2
TARGET=mac sh docs/com.mtk.map/http/network/kit/runtime.sh "$mix/sdl" "$out/test" || exit 2
CC=clang TARGET=mac NC_SDL=1 NC_SDL_CHECK=1 sh "$NATIVE/build.sh" "$tool" "$out/test" > "$out/build.log" 2>&1 || { tail -5 "$out/build.log" | cut -c1-200; exit 1; }
cp "$out/test/lmx_commander" "$out/test/lmx_commander.lmx" "$out/kit/window/" || exit 2
python3 -B dev/k3-work/mac/kit/look.py "$out/kit" "$out/work"
