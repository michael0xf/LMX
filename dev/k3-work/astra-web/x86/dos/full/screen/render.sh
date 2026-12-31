#!/bin/sh
# Share the actual plot rasterizer, paint editing and frame management with
# the SDL port. Only physical coordinates, timing and output differ on DOS.
set -eu
out=$1/dos_canvas.inc
native=$(cd "$(dirname "$0")/../../../../../../../docs/com.mtk.map/lmx_commander/native" && pwd)
gui=$native/gui
{
    sed -n '/^static inline int nc_math_coord/,/^#endif/ {
        /^#endif/!s/Uint8/unsigned char/g
        /^#endif/!p
    }' "$gui/math_plot.h"
    echo '/* Image and Paint code comes directly from the shared headers. */'
} > "$out"
grep -Fq 'nc_math_dot(' "$out"
