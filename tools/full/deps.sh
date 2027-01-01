#!/usr/bin/env bash
# Prerequisites on GitHub-hosted runners.
set -euo pipefail
if [[ $(uname -s) == Darwin ]]; then
    export HOMEBREW_NO_AUTO_UPDATE=1 HOMEBREW_NO_INSTALL_CLEANUP=1
    if [[ $(uname -m) == x86_64 ]]; then
        # Avoid compiling GCC from source on Intel runners.
        prefix="$RUNNER_TEMP/mpi-tools"
        export MAMBA_ROOT_PREFIX="$RUNNER_TEMP/mpi-cache"
        client="$RUNNER_TEMP/micromamba"
        curl -fsSL --max-time 120 --retry 2 https://github.com/mamba-org/micromamba-releases/releases/download/2.3.3-0/micromamba-osx-64 -o "$client"
        echo "d61b4b752be3464e7162688f568327888cd826c5ec14462e44f42816660e77fd  $client" | shasum -a 256 -c -
        chmod +x "$client"
        "$client" create --yes --override-channels --channel conda-forge --prefix "$prefix" \
            mpich bison m4 flex autoconf automake libtool pkg-config ninja
        echo "$prefix/bin" >> "$GITHUB_PATH"
        echo "CMAKE_PREFIX_PATH=$prefix" >> "$GITHUB_ENV"
        echo "MPICH_CC=clang" >> "$GITHUB_ENV"
        # Conda MPICH loads @rpath/libmpi on Intel. Keep the search path
        # on configure's compiled probes when the system shell clears DYLD_*.
        echo "LDFLAGS=-Wl,-rpath,$prefix/lib" >> "$GITHUB_ENV"
        cat > "$RUNNER_TEMP/mpi-probe.c" <<'PROBE'
#include <mpi.h>
int main(void) { int v, minor; return MPI_Get_version(&v, &minor); }
PROBE
        MPICH_CC=clang "$prefix/bin/mpicc" "-Wl,-rpath,$prefix/lib" \
            "$RUNNER_TEMP/mpi-probe.c" -o "$RUNNER_TEMP/mpi-probe"
        "$RUNNER_TEMP/mpi-probe"
        exit 0
    fi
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
