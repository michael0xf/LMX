#!/bin/sh
# Boot the test VM with the same FreeDOS random device required by TLS.
set -eu
out=${1:?output directory}
mkdir -p "$out"
rev=2aa3c663055ea505a9918e81e807deb5d1a61b84
curl -fsSL --retry 3 --proto '=https' --proto-redir '=https' \
    "https://codeload.github.com/robrwo/noise.sys/zip/$rev" -o "$out/noise.zip"
echo "3e87feb1b14fbff3b86583a1928a2d8fb2ddcfb211f12c2029b6c280eca255d0  $out/noise.zip" | sha256sum -c -
unzip -p "$out/noise.zip" "noise.sys-$rev/noise386.sys" > "$out/NOISE386.SYS"
echo "70e026bd958776c25e39498b11b4c5ed006cd82aaf09c24cdba96923be1cfecb  $out/NOISE386.SYS" | sha256sum -c -
