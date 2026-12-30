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
    sed -n '/^typedef struct {$/,/^static struct {$/ {
        /^static struct {$/q
        p
    }' "$gui/picture.h"
    echo 'static struct { NcRaster shown; int active,actual,dx,dy; char message[112]; } photo;'
    sed -n '/^char \*nc_picture_status/,/^static void nc_blit_picture/ {
        /^static void nc_blit_picture/!s/ui\.cw/DOS_CW/g
        /^static void nc_blit_picture/!s/ui\.ch/DOS_CH/g
        /^static void nc_blit_picture/!p
    }' "$gui/picture.h"
    sed '/^static void nc_paint_view/,$d' "$gui/paint.h" |
    awk '/^#include "paint_frames.h"/ {while ((getline p < frames)>0) print p; next} {print}' frames="$gui/paint_frames.h" |
    sed -e '/ui\.press=ui\.select/d' \
        -e 's/Uint64/uint64_t/g' -e 's/SDL_GetTicks()/dos_millis()/g' \
        -e 's/SDL_arraysize(nc_formats)/(sizeof nc_formats\/sizeof *nc_formats)/g'
    echo '#endif'
} > "$out"
for f in nc_math_dot nc_picture_colour nc_paint_put nc_paint_tick; do
    grep -Fq "$f(" "$out" || { echo "Missing canvas method $f" >&2; exit 1; }
done
