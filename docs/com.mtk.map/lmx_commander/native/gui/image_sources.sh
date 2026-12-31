# Sourced with here, dir, out, webp, vendor, name and libs set by the builder.
set -- "$here/image.c" "$vendor/miniz/miniz.c" "$webp/src/dec/"*.c "$webp/src/demux/demux.c"
# C99 spelling, constant alpha threshold, allocation checks and a nonzero
# bit-log argument for a fully transparent frame. Only patch the build copy.
sed -e 's/msf_bit_log(tableIdx - 1)/msf_bit_log(msf_imax(1, tableIdx - 1))/' \
    -e 's/^int msf_gif_alpha_threshold = 0;/int msf_gif_alpha_threshold = 128;/' \
    -e 's/!handle->listHead || !handle->lzwMem/!handle->listHead || !handle->tlbMem || !handle->usedMem || !handle->lzwMem/' \
    -e "s/268'435'456/268435456/g" "$vendor/msf_gif/msf_gif.h" >"$dir/msf_gif.h"
set -- "$@" "$vendor/miniz/miniz_tdef.c" "$vendor/miniz/miniz_tinfl.c" "$webp/src/enc/"*.c
for unit in sharpyuv sharpyuv_cpu sharpyuv_csp sharpyuv_dsp sharpyuv_gamma; do
    set -- "$@" "$webp/sharpyuv/$unit.c"
done
for unit in cost enc lossless_enc ssim alpha_processing cpu dec dec_clip_tables filters lossless rescaler upsampling yuv; do
    set -- "$@" "$webp/src/dsp/$unit.c"
done
for unit in bit_writer_utils huffman_encode_utils quant_levels_utils bit_reader_utils color_cache_utils filters_utils huffman_utils palette \
            quant_levels_dec_utils rescaler_utils random_utils thread_utils; do
    set -- "$@" "$webp/src/utils/$unit.c"
done
. "$here/image_tiff.sh"
. "$here/image_pdfio.sh"
set -- "$@" "-I$vendor/yxml" "$vendor/yxml/yxml.c"
