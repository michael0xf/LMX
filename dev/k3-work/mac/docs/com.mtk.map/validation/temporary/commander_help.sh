#!/bin/sh
# TEMPORARY — сборка и проверка справочника через общий сценарий HTTP (CC, ATOMIC, TARGET).
# From the repository root. Arguments: Tool directory and a new output directory.
set -eu
[ $# = 2 ] && [ ! -e "$2" ] || exit 2
V=docs/com.mtk.map/validation/temporary
case ${TARGET:-$(uname -s)} in
    Linux|Darwin|linux|mac)
        sh docs/runtime_server/native/build.sh "$1" "$2"
        exec python3 -B "$V/commander_help.py" "$2/product/lmx" "$2/keys.sqlite"
        ;;
esac
C=docs/com.mtk.map/lmx_commander
E=$C/examples
MODULES="$C/document.lm2 $C/list.lm2 $E/article.lm2 $E/service.lm2 $E/demo.lm2 $E/agent.lm2 $E/graph.lm2 $E/catalogue.lm2" \
    PROGRAM="$E/program.lm2" EXTRA_PACKAGES="ai sqlite" BUILD_CATALOGUE=1 \
    sh docs/com.mtk.map/http/app/check/build.sh "$1/lmx" "$2"
# the catalogue by the program in LMX (docs/runtime_server/native/catalogue). It runs on the machine that builds: where the target is another one (TARGET=win from
# Linux or macOS), HOSTCC is the compiler of this machine, TinyCC where it is not named
host_cc=${CC:-tcc}
case ${TARGET:-}:$(uname -s) in win:Linux|win:Darwin) host_cc=${HOSTCC:-tcc} ;; esac
(unset TARGET; CC=$host_cc; export CC; sh docs/runtime_server/native/catalogue/build.sh "$1/lmx" "$2/store")
(cd "$2" && store/product/lmx)
sh "$V/commander_catalogue.sh" "$1" "$2"
cp "$E/keys.lmx" "$E/endpoint.md" "$2/"
EXE=
case ${TARGET:-$(uname -s)} in win|MINGW*|MSYS*|CYGWIN*) EXE=.exe ;; esac
python3 -B "$V/commander_help.py" "$2/product/lmx$EXE" "$2/keys.sqlite"
