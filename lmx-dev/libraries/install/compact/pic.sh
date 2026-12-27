#!/bin/sh
# Build the SDK and its static dependencies with identical relocation flags.
exec "$LMX_INSTALL_CC" -fPIC -fvisibility=hidden "$@"
