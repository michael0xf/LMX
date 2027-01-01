# MinGW diagnostic only. Keep all objects, including Win32 device backends.
set(_win "${CMAKE_CURRENT_BINARY_DIR}/mingw")
file(MAKE_DIRECTORY "${_win}")
if(CMAKE_HOST_SYSTEM_NAME STREQUAL "Linux")
    # Both projects use Microsoft's capitalization on case-sensitive hosts.
    file(WRITE "${_win}/Windows.h" "#include <windows.h>\n")
    foreach(target IN ITEMS lmx_cute_sync lmx_matio)
        target_include_directories(${target} PRIVATE "${_win}")
    endforeach()
endif()
# c-ares detects the FIONBIO constant in Winsock. libssh2 uses the same
# cache key for Unix ioctl. Keep the Winsock path for this target alone.
get_target_property(_ssh2 libssh2_static BINARY_DIR)
file(READ "${_ssh2}/libssh2_config.h" _ssh_config)
file(WRITE "${_win}/libssh2_config.h" "${_ssh_config}\n#undef HAVE_FIONBIO\n")
target_include_directories(libssh2_static BEFORE PRIVATE "${_win}")

# Use the collection's own charset decoder and MinGW's math constants.
target_compile_definitions(lmx_ns_parserutils PRIVATE WITHOUT_ICONV_FILTER)
target_compile_definitions(lmx_ns_svgtiny PRIVATE _USE_MATH_DEFINES)

# The Win32 backends use the Microsoft SDK's anonymous unions, COM vtables
# and GetProcAddress conversions. Retain diagnostics on the affected files.
function(full_win32_units target)
    get_target_property(root ${target} SOURCE_DIR)
    get_target_property(units ${target} SOURCES)
    foreach(unit IN LISTS units)
        get_filename_component(name "${unit}" NAME)
        if(name IN_LIST ARGN)
            cmake_path(ABSOLUTE_PATH unit BASE_DIRECTORY "${root}" NORMALIZE)
            set_property(SOURCE "${unit}" TARGET_DIRECTORY ${target}
                APPEND PROPERTY COMPILE_OPTIONS -Wno-error=pedantic)
        endif()
    endforeach()
endfunction()
full_win32_units(event_core_static evutil.c event_iocp.c)
full_win32_units(SDL3-static SDL_dynapi.c SDL_hidapi.c SDL_render_d3d.c
    SDL_render_d3d11.c SDL_render_d3d12.c SDL_shaders_d3d12.c SDL_hid.c
    SDL_windowsevents.c SDL_windowsmessagebox.c SDL_windowsvideo.c
    SDL_windowswindow.c SDL_windowsjoystick.c SDL_rawinputjoystick.c)

# MinGW provides all three aligned allocation operations in the Windows CRT.
# Select them together, so aligned storage is always freed by the matching API.
set(_gb_input "${CMAKE_CURRENT_BINARY_DIR}/collection/extensions/bundles_extra/generated/gb.h")
file(READ "${_gb_input}" _gb)
set(_msvc "#if defined(GB_COMPILER_MSVC)\n\tcase gbAllocation_Alloc:")
string(FIND "${_gb}" "${_msvc}" _allocator)
if(_allocator LESS 0)
    message(FATAL_ERROR "Review the gb allocation adapter after updating the collection")
endif()
string(REPLACE "${_msvc}" "#if defined(GB_SYSTEM_WINDOWS)\n\tcase gbAllocation_Alloc:" _gb "${_gb}")
file(WRITE "${_win}/gb.h" "#include <malloc.h>\n${_gb}")
target_include_directories(lmx_bundle_gb BEFORE PRIVATE "${_win}")

# PDFio's standalone TTF source assumes Microsoft's CRT lacks ssize_t and
# access mode macros. MinGW already supplies both, including 32-bit ssize_t.
set(_ttf "${LMX_PDFIO_SOURCE_DIR}/ttf.c")
file(READ "${_ttf}" _body)
string(REGEX REPLACE "#  define [FRW]_OK[^\n]*" "" _body "${_body}")
string(REPLACE "typedef __int64 ssize_t;" "" _body "${_body}")
file(WRITE "${_win}/ttf.c" "${_body}")
get_target_property(_pdf lmx_pdfio SOURCES)
list(REMOVE_ITEM _pdf "${_ttf}")
set_property(TARGET lmx_pdfio PROPERTY SOURCES "${_pdf};${_win}/ttf.c")

# zlib uses a platform-specific 's' suffix on Windows. Only one static
# implementation is present here, so keep the same archive ID as on Unix.
set_property(TARGET zlibstatic PROPERTY ARCHIVE_OUTPUT_NAME z)

# GNU COFF weak references cannot satisfy callers in different object files.
# The EA functions are already namespaced. Their five fallback definitions
# have no competing provider inside this image, so give them normal linkage.
get_target_property(_ea_sources lmx_ea_libc SOURCES)
foreach(unit IN ITEMS string/memset.c string/memmove.c stdlib/rand.c)
    set(_file "${LMX_BUNDLES_VENDOR_DIR}/ea_libc/src/${unit}")
    set_property(DIRECTORY APPEND PROPERTY CMAKE_CONFIGURE_DEPENDS "${_file}")
    file(READ "${_file}" _body)
    string(REPLACE "__attribute__((weak))" "" _body "${_body}")
    string(REPLACE "/" "_" _name "ea_${unit}")
    file(WRITE "${_win}/${_name}" "#include \"ea_host_headers.h\"\n#include \"ea_namespace.h\"\n${_body}")
    list(FILTER _ea_sources EXCLUDE REGEX "/${_name}$")
    list(APPEND _ea_sources "${_win}/${_name}")
endforeach()
set_property(TARGET lmx_ea_libc PROPERTY SOURCES "${_ea_sources}")
