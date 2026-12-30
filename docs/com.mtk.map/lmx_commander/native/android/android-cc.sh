#!/bin/sh
# Android shared libraries need PIC objects from every static archive.
exec "$ANDROID_REAL_CC" -fPIC "$@"
