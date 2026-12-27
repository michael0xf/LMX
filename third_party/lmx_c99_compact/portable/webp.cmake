# Commander uses the decoder and the frame iterator, without the encoder,
# muxer, animation player or architecture-specific implementations.
function(webp_omit path first after)
    file(READ "${dir}/${path}" text)
    string(FIND "${text}" "${first}" start)
    if(start LESS 0)
        message(FATAL_ERROR "Review libwebp ${path}: missing ${first}")
    endif()
    string(SUBSTRING "${text}" 0 ${start} prefix)
    string(SUBSTRING "${text}" ${start} -1 tail)
    string(FIND "${tail}" "${after}" stop)
    if(stop LESS 1)
        message(FATAL_ERROR "Review libwebp ${path}: missing ${after}")
    endif()
    string(SUBSTRING "${tail}" ${stop} -1 tail)
    file(WRITE "${dir}/${path}" "${prefix}${tail}")
endfunction()

macro(prepare_webp)
    # Keep the upstream scalar functions and the ARM64 bit-reader width.
    webp_omit(src/dsp/cpu.h "// x86 defines." "#if defined(__aarch64__) || defined(_M_ARM64)")
    webp_omit(src/dsp/cpu.h "#if defined(WEBP_USE_NEON) && !defined(WEBP_HAVE_NEON)" "#ifndef WEBP_DSP_OMIT_C_CODE")
    # A non-null scalar selector makes NULL a valid first-call sentinel.
    # The original sentinel casts an object address to a function pointer.
    file(READ "${dir}/src/dsp/cpu.h" cpu)
    string(REPLACE "(VP8CPUInfo)&func##_last_cpuinfo_used" "NULL" cpu "${cpu}")
    file(WRITE "${dir}/src/dsp/cpu.h" "${cpu}")
    # On compilers without byte-swap builtins use libwebp's portable C path.
    webp_omit(src/utils/endian_inl_utils.h "#elif defined(__i386__) || defined(__x86_64__)" "#elif defined(_MSC_VER)")
    webp_omit(src/utils/endian_inl_utils.h "#elif defined(__x86_64__)" "#elif defined(_MSC_VER)")
endmacro()

package(webp media:libwebp "BSD-3-Clause AND LicenseRef-WebM-Patent-Grant"
    SOURCES src/dec/alpha_dec.c src/dec/buffer_dec.c src/dec/frame_dec.c src/dec/idec_dec.c
        src/dec/io_dec.c src/dec/quant_dec.c src/dec/tree_dec.c src/dec/vp8_dec.c
        src/dec/vp8l_dec.c src/dec/webp_dec.c src/demux/demux.c
        src/dsp/alpha_processing.c src/dsp/dec.c src/dsp/dec_clip_tables.c src/dsp/filters.c
        src/dsp/lossless.c src/dsp/rescaler.c src/dsp/upsampling.c src/dsp/yuv.c
        src/utils/bit_reader_utils.c src/utils/color_cache_utils.c src/utils/filters_utils.c
        src/utils/huffman_utils.c src/utils/palette.c src/utils/quant_levels_dec_utils.c
        src/utils/rescaler_utils.c src/utils/random_utils.c src/utils/thread_utils.c src/utils/utils.c
    HEADERS src/dec/alphai_dec.h src/dec/common_dec.h src/dec/vp8_dec.h src/dec/vp8i_dec.h
        src/dec/vp8li_dec.h src/dec/webpi_dec.h src/dsp/cpu.h src/dsp/dsp.h
        src/dsp/lossless.h src/dsp/lossless_common.h src/dsp/yuv.h
        src/utils/bit_reader_inl_utils.h src/utils/bit_reader_utils.h src/utils/color_cache_utils.h
        src/utils/endian_inl_utils.h src/utils/filters_utils.h src/utils/huffman_utils.h
        src/utils/palette.h src/utils/quant_levels_dec_utils.h src/utils/random_utils.h
        src/utils/rescaler_utils.h src/utils/thread_utils.h src/utils/utils.h
        src/webp/decode.h src/webp/demux.h src/webp/encode.h src/webp/format_constants.h
        src/webp/mux.h src/webp/mux_types.h src/webp/types.h
    INCLUDES src
    NOTICE "Scalar VP8/VP8L decoder and WebPDemux frame iterator. CPU dispatch and inline x86 assembly omitted. No encoder, muxer or WebPAnimDecoder."
    IMPLEMENTATION [=[#include "src/dsp/cpu.h"
static int ScalarOnly(CPUFeature feature) { (void)feature; return 0; }
VP8CPUInfo VP8GetCPUInfo = ScalarOnly;]=]
    SAMPLE [=[#include <webp/decode.h>
#include <webp/demux.h>
int main(void) {
    static const uint8_t pixel[] = {
        82,73,70,70,30,0,0,0,87,69,66,80,86,80,56,76,17,0,0,0,
        47,0,0,0,16,7,80,145,50,20,167,128,129,136,232,127,0,0
    };
    const WebPData input = {pixel, sizeof pixel};
    WebPDemuxer *source = WebPDemux(&input);
    WebPIterator frame;
    uint8_t out[4];
    int ok = 0;
    if (!source) return 1;
    if (WebPDemuxGetFrame(source, 1, &frame)) {
        ok = frame.width == 1 && frame.height == 1 &&
             WebPDecodeRGBAInto(frame.fragment.bytes, frame.fragment.size, out, 4, 4) &&
             out[0] == 12 && out[1] == 34 && out[2] == 56 && out[3] == 128;
        WebPDemuxReleaseIterator(&frame);
    }
    WebPDemuxDelete(source);
    return !ok;
}]=])
