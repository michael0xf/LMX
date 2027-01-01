# libxml2 is independent of the MPI implementation required by netCDF.
# Reuse the same C99 source preparation and bundled ZLIB target.
function(full_cross_xml)
    get_target_property(_compact lmx_c99_all SOURCE_DIR)
    set(LIBXML_VENDOR "${_compact}/vendor/libxml2")
    set(LIBXML_VIEW "${CMAKE_CURRENT_BINARY_DIR}/xml2-source")
    include("${_compact}/extensions/scientific_netcdf/prepare_libxml2.cmake")
    if(MINGW AND NOT EXISTS "${LIBXML_VIEW}/win32/libxml2.rc")
        # The compact archive omits the DLL version resource. No resource
        # belongs in the static archive, and every C unit is still built.
        file(READ "${LIBXML_VIEW}/CMakeLists.txt" _xml_cmake)
        string(REPLACE "list(APPEND LIBXML2_SRCS win32/libxml2.rc)" ""
            _xml_cmake "${_xml_cmake}")
        file(WRITE "${LIBXML_VIEW}/CMakeLists.txt" "${_xml_cmake}")
    endif()
    set(BUILD_SHARED_LIBS OFF)
    set(ZLIB_LIBRARY LMX::zlib)
    set(ZLIB_INCLUDE_DIR "${_compact}/vendor/zlib")
    set(LIBXML2_WITH_PROGRAMS OFF)
    set(LIBXML2_WITH_TESTS OFF)
    set(LIBXML2_WITH_LEGACY ON)
    set(LIBXML2_WITH_SCHEMATRON ON)
    set(LIBXML2_WITH_TLS OFF)
    if(MINGW)
        # Use libxml2's own encodings. The MinGW CRT has no iconv.
        set(LIBXML2_WITH_ICONV OFF)
    endif()
    add_subdirectory("${LIBXML_VIEW}" xml2 EXCLUDE_FROM_ALL)
    target_compile_definitions(LibXml2 PRIVATE _DEFAULT_SOURCE=1)
    target_link_libraries(lmx_c99_all INTERFACE LibXml2)
endfunction()
full_cross_xml()
