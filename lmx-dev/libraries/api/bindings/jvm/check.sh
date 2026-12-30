#!/bin/sh
# Linux. The optional second argument names a trusted test module.
set -eu
sdk=$(cd "$1" && pwd)
: "${JNA_JAR:?Set JNA_JAR to the absolute path to jna-5.17.0.jar}"
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export LMX_LIBRARY="$sdk/liblmx.so"
cp="$tmp:$JNA_JAR"
javac -encoding UTF-8 -cp "$JNA_JAR" -d "$tmp" src/lmx/*.java Example.java
java -cp "$cp" Example 7200000 ${2:+"$2"}
kotlinc Example.kt -cp "$cp" -d "$tmp/kotlin"
kotlin -cp "$cp:$tmp/kotlin" ExampleKt 7200000
