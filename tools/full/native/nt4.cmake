# NT4 profile. Do not increase WINVER, enable SSE, or claim Vista functions.
foreach(unit IN ITEMS lmx_sqlite3 lmx_sobol)
    target_compile_options(${unit} PRIVATE -include "${CMAKE_CURRENT_LIST_DIR}/nt4-lock.h")
endforeach()

# MinGW 32 uses 32-bit time_t, _finddatai64_t and ssize_t. Select the CRT's
# actual find data layout and Libevent's existing time_t/gmtime branch.
target_compile_options(lmx_isocline PRIVATE -include "${CMAKE_CURRENT_LIST_DIR}/nt4-console.h")
file(WRITE "${_win}/time32.h" "#include <event2/event-config.h>\n#undef EVENT__HAVE__GMTIME64_S\n#undef EVENT__HAVE__GMTIME64\n")
target_compile_options(event_core_static PRIVATE -include "${_win}/time32.h")
file(READ "${LMX_PDFIO_SOURCE_DIR}/pdfio.h" _pdf_header)
string(REPLACE "typedef __int64 ssize_t;" "" _pdf_header "${_pdf_header}")
file(WRITE "${_win}/pdfio/pdfio.h" "${_pdf_header}")
target_include_directories(lmx_pdfio BEFORE PUBLIC "${_win}/pdfio")
target_compile_options(lmx_pdfio PRIVATE -include "${_win}/pdfio/pdfio.h")

# inet_pton/inet_ntop are Vista imports. The bundled event library also
# handles both IPv4 and IPv6 without those imports.
file(WRITE "${_win}/address.h" [=[
#include <winsock2.h>
#include <event2/util.h>
#define inet_pton evutil_inet_pton
#define inet_ntop evutil_inet_ntop
]=])
target_compile_options(lmx_cute_net PRIVATE -include "${_win}/address.h")
target_link_libraries(lmx_cute_net PRIVATE event_core_static)

# Dyad's XP target override would import getaddrinfo from ws2_32. Use
# the MinGW compatibility layer with its legacy resolver fallback.
get_target_property(_dyad lmx_sys_dyad BINARY_DIR)
file(READ "${_dyad}/dyad-win32-view.c" _source)
string(REPLACE "#define _WIN32_WINNT 0x501" "" _source "${_source}")
string(REPLACE "#include <ws2tcpip.h>" "#include <ws2tcpip.h>\n#include <wspiapi.h>" _source "${_source}")
file(WRITE "${_dyad}/dyad-win32-view.c" "${_source}")

# Preserve the i486 x87 backend. Force actual double stores on GCC, before
# allowing H3's documented extended precision mode. No SSE required.
target_compile_options(h3 PRIVATE -ffloat-store -fexcess-precision=standard)
target_compile_definitions(h3 PRIVATE H3_SKIP_FLT_EVAL_METHOD_CHECK=1)
# The pre-Vista WideCharToMultiByte API only accepts zero flags for UTF-8.
target_compile_definitions(lmx_bundle_gb PRIVATE WC_ERR_INVALID_CHARS=0)
