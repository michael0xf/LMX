# Android NDK and Zig musl cross diagnostics only. Clang's -pedantic-errors
# rejects vendor C99 declarations, JNI callback tables and Bionic's inline
# libc headers. Preserve -std=c99 and print those warnings on affected targets.
if(CMAKE_C_COMPILER_ID MATCHES "Clang")
    foreach(_target IN ITEMS
            SDL3-static event_core_static event_extra_static event_pthreads_static
            jansson lmx_arc_mpack lmx_bundle_gb lmx_cephes lmx_correct lmx_cute_net
            lmx_cute_sound lmx_cute_sync lmx_documents_gumbo lmx_documents_libyaml
            lmx_fixkalman lmx_fixmatrix lmx_kissfft lmx_klib lmx_liquid_dsp
            lmx_llhttp lmx_lsoda lmx_media_h264bsd lmx_nnabla_c_runtime lmx_nnom
            lmx_pffft lmx_quadpack lmx_quadrature_api lmx_quiet lmx_storage_flashdb
            lmx_stroud lmx_tinn lmx_tlsf lmx_tommath lmx_wavelib
            lmx_xlsxio_read lmx_xlsxio_write)
        if(TARGET ${_target})
            get_target_property(_options ${_target} COMPILE_OPTIONS)
            if(_options)
                list(TRANSFORM _options REPLACE "^-pedantic-errors$" "-Wpedantic")
                set_property(TARGET ${_target} PROPERTY COMPILE_OPTIONS "${_options}")
            endif()
        endif()
    endforeach()
endif()

# libxml2 is independent of the MPI implementation required by netCDF.
# Reuse the same C99 source preparation and bundled ZLIB target.
function(full_cross_xml)
    get_target_property(_compact lmx_c99_all SOURCE_DIR)
    set(LIBXML_VENDOR "${_compact}/vendor/libxml2")
    set(LIBXML_VIEW "${CMAKE_CURRENT_BINARY_DIR}/xml2-source")
    include("${_compact}/extensions/scientific_netcdf/prepare_libxml2.cmake")
    set(BUILD_SHARED_LIBS OFF)
    set(ZLIB_LIBRARY LMX::zlib)
    set(ZLIB_INCLUDE_DIR "${_compact}/vendor/zlib")
    set(LIBXML2_WITH_PROGRAMS OFF)
    set(LIBXML2_WITH_TESTS OFF)
    set(LIBXML2_WITH_LEGACY ON)
    set(LIBXML2_WITH_SCHEMATRON ON)
    set(LIBXML2_WITH_TLS OFF)
    add_subdirectory("${LIBXML_VIEW}" xml2 EXCLUDE_FROM_ALL)
    target_compile_definitions(LibXml2 PRIVATE _DEFAULT_SOURCE=1)
    target_link_libraries(lmx_c99_all INTERFACE LibXml2)
endfunction()
full_cross_xml()

if(ANDROID)
    # WebP's portable build adds -mno-sse2. SSE2 is part of the x86_64
    # calling convention even for code without explicit SIMD instructions.
    if(ANDROID_ABI STREQUAL "x86_64")
        foreach(_target IN ITEMS sharpyuv webpdecode webpdspdecode webputilsdecode
                webpdecoder webpencode webpdsp webputils webp webpdemux libwebpmux)
            if(TARGET ${_target})
                target_compile_options(${_target} PRIVATE -msse2)
            endif()
        endforeach()
    endif()
    return()
endif()

# musl gates NSIG, NI_MAXHOST and gmtime_r declarations behind feature macros.
foreach(_target IN ITEMS event_core_static event_extra_static event_pthreads_static)
    if(TARGET ${_target})
        target_compile_definitions(${_target} PRIVATE _GNU_SOURCE=1
            EVENT__HAVE_STRSEP=1 EVENT__HAVE_STRTOK_R=1)
    endif()
endforeach()

# The bundled ARM64 port already uses portable compiler atomics, memcpy,
# monotonic time and Linux gettid. Reuse those changes on the generated RV64
# view, replacing the ARM-only spin hint by a scheduler yield.
function(full_riscv_bundles)
    get_target_property(_bundle lmx_bundle_gb SOURCE_DIR)
    get_target_property(_out lmx_bundle_gb BINARY_DIR)
    set(_gen "${_out}/generated")
    file(READ "${_gen}/gb.h" text)
    include("${_bundle}/gb_aarch64.cmake")
    string(REPLACE "defined(__arm__) || defined(__aarch64__)" "defined(__riscv)" text "${text}")
    string(REPLACE "__aarch64__" "__riscv" text "${text}")
    string(REPLACE "GB_CPU_ARM" "GB_CPU_RISCV" text "${text}")
    string(REPLACE [=[__asm__ __volatile__("yield" ::: "memory");]=]
        "(void)sched_yield();" text "${text}")
    file(WRITE "${_gen}/gb.h" "#include <sched.h>\n${text}")

    # musl lacks the glibc cache line sysconf selector. Use the library's
    # own compile-time padding size when the runtime query is unavailable.
    file(READ "${_gen}/cute_sync.h" text)
    string(REPLACE "return (int)sysconf(_SC_LEVEL1_DCACHE_LINESIZE);"
        "return CUTE_SYNC_CACHELINE_SIZE;" text "${text}")
    file(WRITE "${_gen}/cute_sync.h" "${text}")
endfunction()
full_riscv_bundles()
