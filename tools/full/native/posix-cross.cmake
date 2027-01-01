# Android NDK and Zig musl cross builds. Clang's -pedantic-errors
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

# The native Sodium.cmake rejects cross compilation before configuring.
# Supply the target triplet and toolchain explicitly to the same offline
# Autoconf release. No target executables run on the build host.
function(full_cross_sodium)
    include(ExternalProject)
    get_target_property(_compact lmx_c99_all SOURCE_DIR)
    find_program(_make NAMES gmake make REQUIRED)
    set(_source "${_compact}/vendor/libsodium")
    set(_out "${CMAKE_CURRENT_BINARY_DIR}/sodium")
    set(_lib "${_out}/src/libsodium/.libs/libsodium.a")
    set(_cc "${CMAKE_C_COMPILER}")
    if(ANDROID)
        if(ANDROID_ABI STREQUAL "arm64-v8a")
            set(_host aarch64-linux-android)
        elseif(ANDROID_ABI STREQUAL "x86_64")
            set(_host x86_64-linux-android)
        else()
            message(FATAL_ERROR "Unsupported Android ABI: ${ANDROID_ABI}")
        endif()
        get_filename_component(_bin "${_cc}" DIRECTORY)
        set(_cc "${_bin}/${_host}${LMX_ANDROID_API}-clang")
    else()
        set(_host riscv64-linux-musl)
    endif()
    ExternalProject_Add(full_sodium_build
        SOURCE_DIR "${_source}" BINARY_DIR "${_out}"
        DOWNLOAD_COMMAND "" UPDATE_COMMAND "" PATCH_COMMAND ""
        CONFIGURE_COMMAND "${CMAKE_COMMAND}" -E env --unset=CFLAGS --unset=CPPFLAGS
            --unset=LDFLAGS --unset=LIBS "CC=${_cc} -std=c99" "AR=${CMAKE_AR}"
            "RANLIB=${CMAKE_RANLIB}" ac_cv_prog_cc_c23=no ac_cv_prog_cc_c11=no
            sh "${_source}/configure" "--host=${_host}"
            --disable-shared --enable-static --with-pic --disable-maintainer-mode
            --disable-dependency-tracking --disable-opt
        BUILD_COMMAND "${_make}" -j4
        INSTALL_COMMAND "" BUILD_BYPRODUCTS "${_lib}")
    add_library(lmx_sodium STATIC IMPORTED GLOBAL)
    file(MAKE_DIRECTORY "${_out}/src/libsodium/include")
    set_target_properties(lmx_sodium PROPERTIES
        IMPORTED_LOCATION "${_lib}"
        INTERFACE_INCLUDE_DIRECTORIES "${_out}/src/libsodium/include;${_source}/src/libsodium/include;${_source}/src/libsodium/include/sodium"
        INTERFACE_COMPILE_DEFINITIONS SODIUM_STATIC)
    add_dependencies(lmx_sodium full_sodium_build)
    add_library(LMX::sodium ALIAS lmx_sodium)
    target_link_libraries(lmx_c99_all INTERFACE LMX::sodium)
endfunction()
full_cross_sodium()

# Combine every archive with the runtime objects, without linker GC.
# Reuse the same storage, clock and header implementation objects as native.
get_target_property(_compact lmx_c99_all SOURCE_DIR)
add_library(lmx_partial_ports OBJECT EXCLUDE_FROM_ALL
    "${CMAKE_CURRENT_LIST_DIR}/fatfs.c" "${CMAKE_CURRENT_LIST_DIR}/lwip.c"
    "${CMAKE_CURRENT_LIST_DIR}/mint.c" "${CMAKE_CURRENT_LIST_DIR}/utensil.c"
    "${_compact}/src/stb/stb_leakcheck.c")
set_target_properties(lmx_partial_ports PROPERTIES
    POSITION_INDEPENDENT_CODE ON C_STANDARD 99 C_STANDARD_REQUIRED ON C_EXTENSIONS OFF)
target_compile_definitions(lmx_partial_ports PRIVATE _DEFAULT_SOURCE=1)
target_link_libraries(lmx_partial_ports PRIVATE LMX::fatfs LMX::sodium
    LMX::mint LMX::utensil LMX::stb_headers)

if(ANDROID AND TARGET LMX::mysql AND TARGET LMX::pq)
    include("${CMAKE_CURRENT_LIST_DIR}/../android-clients.cmake")
endif()

set(_partial "${CMAKE_BINARY_DIR}/partial.o")
set_source_files_properties("${_partial}" PROPERTIES GENERATED TRUE EXTERNAL_OBJECT TRUE)
add_library(lmx_partial SHARED EXCLUDE_FROM_ALL "${_partial}" $<TARGET_OBJECTS:lmx_partial_ports>)
if(LMX_GRAPHICS_SOKOL_BACKEND STREQUAL "VULKAN")
    find_package(Vulkan REQUIRED)
    target_link_libraries(lmx_partial PRIVATE Vulkan::Vulkan)
endif()
set_target_properties(lmx_partial PROPERTIES LINKER_LANGUAGE C OUTPUT_NAME lmx_full
    LIBRARY_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/unstripped")
if(TARGET LMX::pnetcdf)
    find_package(MPI REQUIRED COMPONENTS C)
    target_link_libraries(lmx_partial PRIVATE MPI::MPI_C)
endif()
# Zig otherwise strips local names during a MinSizeRel shared link.
target_link_options(lmx_partial PRIVATE -g -Wl,--no-gc-sections -Wl,-z,defs)
file(GENERATE OUTPUT "${CMAKE_BINARY_DIR}/partial-ports.txt"
    CONTENT "$<JOIN:$<TARGET_OBJECTS:lmx_partial_ports>,\n>\n")
target_link_libraries(lmx_partial PRIVATE m dl)
if(ANDROID)
    target_link_options(lmx_partial PRIVATE -Wl,-z,max-page-size=16384)
    # SDL's Android backend includes C++ objects in an otherwise C-only graph.
    # Use the same shared NDK runtime shipped by Commander.
    target_link_libraries(lmx_c99_all INTERFACE c++_shared)
    target_link_libraries(lmx_partial PRIVATE c++_shared android log EGL GLESv1_CM GLESv2 GLESv3 OpenSLES jnigraphics)
endif()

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
