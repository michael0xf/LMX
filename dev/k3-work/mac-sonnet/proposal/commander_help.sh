#!/bin/sh
# TEMPORARY — сборка и проверка примера справочника Commander из корня LMX, TinyCC на Linux, Mac и Windows: тем же путём, что http-приложение (check/build.sh).
# Arguments: Tool directory (the tool of this machine and its lmx.build) and a new output directory. CC, ATOMIC and TARGET as build.sh reads them.
set -eu
C=docs/com.mtk.map/lmx_commander
E=$C/examples
MODULES="$C/document.lm2 $C/list.lm2 $E/article.lm2 $E/service.lm2 $E/demo.lm2" PROGRAM="$E/program.lm2" sh docs/com.mtk.map/http/app/check/build.sh "$1/lmx" "$2"
EXE=
case ${TARGET:-$(uname -s)} in win|MINGW*|MSYS*|CYGWIN*) EXE=.exe ;; esac
python3 -B docs/com.mtk.map/validation/temporary/commander_help.py "$2/product/lmx$EXE"
