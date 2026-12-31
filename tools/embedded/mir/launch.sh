#!/usr/bin/env bash
set -eu
here=$(dirname "$(realpath "$0")")
ulimit -s 65536
args=(-L"$here" -llmxlibraries "$here/commander.bmir")
if [[ -f "$here/sdl.bmir" ]]; then
    # Respect user and desktop settings. A minimal host can use the presets
    # built from the very same source as the private ALSA client.
    if [[ -r "$here/alsa/alsa.conf" && ! -r /usr/share/alsa/alsa.conf &&
          -z ${ALSA_CONFIG_DIR:-} && -z ${ALSA_CONFIG_PATH:-} ]]; then
        export ALSA_CONFIG_DIR="$here/alsa"
    fi
    args+=(-lSDL3 -lncfont -lnc_image "$here/sdl.bmir")
fi
# Eager code generation before starting any worker threads. With -el,
# concurrent first calls could race while c2m was compiling a function.
exec "$here/c2m" -w "${args[@]}" -O0 -eg "$@"
