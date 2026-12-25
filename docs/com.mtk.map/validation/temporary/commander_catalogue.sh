#!/bin/sh
# TEMPORARY — publish only the reference document, using the same Tool, CC and SQLite package.
set -eu
C=docs/com.mtk.map/lmx_commander
E=$C/examples
R=docs/runtime_server
work=$2/catalogue
MODULES="$C/document.lm2 $E/article.lm2 $E/catalogue/publish.lm2" \
    PROGRAM="$E/catalogue/program.lm2" EXTRA_PACKAGES=sqlite \
    sh docs/com.mtk.map/http/app/check/build.sh "$1/lmx" "$work"
# Copy only the inputs of the publisher. No symbolic links or writes in the checkout.
for file in "$E/keys.lmx" "$E/catalogue/publication.sql" "$R/schema/catalogue.sql" "$R/fixtures/catalogue/queries/00_validate.sql"; do
    mkdir -p "$work/$(dirname "$file")"
    cp "$file" "$work/$file"
done
EXE=
case ${TARGET:-$(uname -s)} in win|MINGW*|MSYS*|CYGWIN*) EXE=.exe ;; esac
(cd "$work" && "./product/lmx$EXE")
mv "$work/keys.sqlite" "$2/keys.sqlite"
