# hiredis defines its own feature profile in fmacros.h before any system
# header. The global definition uses "=1", while that header uses no value.
target_compile_options(lmx_db_hiredis PRIVATE -U_DARWIN_C_SOURCE)

# These system libraries are detected by the nested APR-util/libxml2 builds.
# Imported static archive paths do not carry their private dependencies.
target_link_libraries(full_inventory PRIVATE iconv)

# Xcode's x86_64 math headers declare _Float16 functions. Restore baseline
# SSE2 on the portable WebP code too, after libwebp's source options.
if(CMAKE_SYSTEM_PROCESSOR MATCHES "^(x86_64|AMD64)$")
    foreach(_part IN ITEMS sharpyuv webpdecode webpdspdecode webputilsdecode
            webpdecoder webpencode webpdsp webputils webp webpdemux libwebpmux)
        if(TARGET ${_part})
            target_compile_options(${_part} PRIVATE -msse2)
        endif()
    endforeach()
endif()
