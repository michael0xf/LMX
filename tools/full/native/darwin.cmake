# hiredis defines its own feature profile in fmacros.h before any system
# header. The global definition uses "=1", while that header uses no value.
target_compile_options(lmx_db_hiredis PRIVATE -U_DARWIN_C_SOURCE)

# These system libraries are detected by the nested APR-util/libxml2 builds.
# Imported static archive paths do not carry their private dependencies.
target_link_libraries(full_inventory PRIVATE iconv)
