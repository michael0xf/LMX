#!/bin/sh
# compact/pic.sh has already selected PIC and hidden visibility.
set -eu
case " $* " in
    *' -c '*) ;;
    *' -shared '*) set -- "$@" -Wl,-soname,liblmx.so -Wl,-z,max-page-size=16384 ;;
    *) set -- "$@" -Wl,-z,max-page-size=16384 ;;
esac
exec "${ANDROID_REAL_CC:?}" "$@"
