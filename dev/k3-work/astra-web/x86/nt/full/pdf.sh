#!/bin/bash
# Keep the POSIX type supplied by the 32-bit MinGW headers.
set -eu
here=$1/gui
shift
sed -e '/^here=/d' -e '/^\. .*image_pdfio.sh/a sed -i "/^typedef __int64 ssize_t;/d" "$dir/pdfio/pdfio.h" "$dir/pdfio/ttf.c"' "$here/../pdf/build.sh" > "$2-pdf.sh"
. "$2-pdf.sh"
