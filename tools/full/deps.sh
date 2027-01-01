#!/usr/bin/env bash
# Prerequisites on GitHub-hosted runners.
set -euo pipefail
if [[ $(uname -s) == Darwin ]]; then
    brew install open-mpi ninja autoconf automake libtool pkgconf bison flex m4
    for p in bison flex m4; do echo "$(brew --prefix "$p")/bin" >> "$GITHUB_PATH"; done
else
    sudo apt-get update -qq
    sudo apt-get install -y --no-install-recommends ninja-build libopenmpi-dev openmpi-bin uuid-dev \
      libgl1-mesa-dev libx11-dev libxext-dev libxcursor-dev libxrandr-dev libxfixes-dev \
      libxss-dev libxtst-dev libxi-dev libxkbcommon-dev libasound2-dev libfreetype-dev \
      libfontconfig1-dev libexpat1-dev libssl-dev libzstd-dev zlib1g-dev libxml2-dev \
      libxslt1-dev libbz2-dev liblzma-dev autoconf automake libtool pkg-config m4 flex libfl2 bison perl
fi
