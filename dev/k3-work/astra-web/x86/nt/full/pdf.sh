#!/bin/bash
# Reuse the terminal TIFF/PDF objects and the GUI's msf_gif preparation.
set -eu
here=$1/gui
shift
vendor=$1
dir=$2
python3 "$(dirname "$0")/codecs.py" "$here" "$dir"
sed -n '/^sed -e .*msf_bit_log/,/msf_gif.h" >.*msf_gif.h"$/p' "$here/build_image.sh" > "$dir/msf.sh"
. "$dir/msf.sh"
test -s "$dir/msf_gif.h"
# Keep the POSIX type supplied by the 32-bit MinGW headers.
sed -e '/^here=/d' -e 's|-DNC_IMAGE_TERMINAL|-DNC_IMAGE_TERMINAL -I"$dir"|' -e 's|"$here/image.c"|"$dir/image.c"|' \
    -e '/^\. .*image_pdfio.sh/a sed -i "/^typedef __int64 ssize_t;/d" "$dir/pdfio/pdfio.h" "$dir/pdfio/ttf.c"' \
    "$here/../pdf/build.sh" > "$dir-pdf.sh"
. "$dir-pdf.sh"
