# APR ships its own Win32 implementations and source lists. Keep the target
# headers separate from the host compiler used to generate the escape table.
function(full_mingw_apr)
    get_target_property(_compact lmx_c99_all SOURCE_DIR)
    set(_vendor "${_compact}/vendor")
    set(_out "${CMAKE_CURRENT_BINARY_DIR}/win-apr")
    set(_apr "${_out}/apr-build")
    set(_apu "${_out}/apu-build")
    file(COPY "${_vendor}/apr" DESTINATION "${_out}")
    include("${_compact}/extensions/platform_extra/prepare_views.cmake")
    lmx_platform_c99_view(apr-util "${_vendor}/apr-util" "${_out}/apr-util")
    find_program(_hostcc NAMES cc gcc clang NO_CMAKE_FIND_ROOT_PATH REQUIRED)
    file(READ "${_vendor}/apr/CMakeLists.txt" _source)
    string(REPLACE "$<TARGET_FILE:gen_test_char>" "${_out}/host-gen" _source "${_source}")
    file(WRITE "${_out}/apr/CMakeLists.txt" "${_source}")

    # MinGW needs the full Winsock declarations before APR's subset of
    # windows.h. The interlocked operations accept LONG* in the MinGW SDK.
    set(_flags "${CMAKE_C_FLAGS} -include winsock2.h -include windows.h -include ws2tcpip.h -include iphlpapi.h -include mswsock.h -Wno-error=incompatible-pointer-types")
    if(LMX_PORT_NT4)
        # Keep _WIN32_WINNT=0x0400. The old SDK omits the Vista typedefs,
        # but APR already looks these two optional symbols up at runtime.
        set(_misc include/arch/win32/apr_arch_misc.h)
        file(READ "${_vendor}/apr/${_misc}" _header)
        string(REPLACE "NET_IFINDEX" "ULONG" _header "${_header}")
        string(REPLACE "NETIOAPI_API_" "WINAPI" _header "${_header}")
        file(WRITE "${_out}/apr/${_misc}" "${_header}")
        set(_address network_io/unix/sockaddr.c)
        file(READ "${_vendor}/apr/${_address}" _body)
        string(REPLACE "defined(HAVE_IF_INDEXTONAME) && defined(_MSC_VER)"
            "defined(HAVE_IF_INDEXTONAME) && defined(__MINGW32__)" _body "${_body}")
        file(WRITE "${_out}/apr/${_address}"
            "#ifndef IF_NAMESIZE\n#define IF_NAMESIZE 256\n#endif\n${_body}")
        string(APPEND _flags " -include wspiapi.h")
    endif()
    set(_cmake "${CMAKE_COMMAND}" -G Ninja -DCMAKE_SYSTEM_NAME=Windows
        "-DCMAKE_SYSTEM_PROCESSOR=${CMAKE_SYSTEM_PROCESSOR}" "-DCMAKE_C_COMPILER=${CMAKE_C_COMPILER}"
        "-DCMAKE_BUILD_TYPE=${CMAKE_BUILD_TYPE}" "-DCMAKE_FIND_ROOT_PATH=${CMAKE_FIND_ROOT_PATH}"
        -DCMAKE_FIND_ROOT_PATH_MODE_INCLUDE=ONLY -DCMAKE_FIND_ROOT_PATH_MODE_LIBRARY=ONLY
        -DCMAKE_FIND_ROOT_PATH_MODE_PACKAGE=ONLY -DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DINSTALL_PDB=OFF)
    add_custom_command(OUTPUT "${_apr}/libapr-1.a"
        COMMAND "${_hostcc}" -DWIN32 "${_vendor}/apr/tools/gen_test_char.c" -o "${_out}/host-gen"
        COMMAND ${_cmake} -S "${_out}/apr" -B "${_apr}" "-DCMAKE_C_FLAGS=${_flags}"
        COMMAND "${CMAKE_COMMAND}" --build "${_apr}" --target apr-1 -j2
        DEPENDS "${_vendor}/apr/CMakeLists.txt" "${_vendor}/apr/tools/gen_test_char.c"
        VERBATIM)
    add_custom_command(OUTPUT "${_apu}/libaprutil-1.a"
        COMMAND ${_cmake} -S "${_out}/apr-util" -B "${_apu}"
            "-DCMAKE_C_FLAGS=${_flags} -I${_vendor}/apr/include"
            "-DAPR_INCLUDE_DIR=${_apr}" "-DAPR_LIBRARIES=${_apr}/libapr-1.a"
            "-DEXPAT_INCLUDE_DIR=${_vendor}/expat/lib" "-DEXPAT_LIBRARY=$<TARGET_FILE:LMX::expat>"
        COMMAND "${CMAKE_COMMAND}" --build "${_apu}" --target aprutil-1 -j2
        DEPENDS "${_apr}/libapr-1.a" "${_vendor}/apr-util/CMakeLists.txt" LMX::expat
        VERBATIM)
    add_custom_target(win_apr_build DEPENDS "${_apr}/libapr-1.a")
    add_custom_target(win_apu_build DEPENDS "${_apu}/libaprutil-1.a")
    add_library(lmx_apr STATIC IMPORTED GLOBAL)
    add_library(lmx_apr_util STATIC IMPORTED GLOBAL)
    add_dependencies(lmx_apr win_apr_build)
    add_dependencies(lmx_apr_util win_apu_build)
    set_target_properties(lmx_apr PROPERTIES IMPORTED_LOCATION "${_apr}/libapr-1.a"
        INTERFACE_LINK_LIBRARIES "ws2_32;rpcrt4;iphlpapi;mswsock;advapi32")
    set_target_properties(lmx_apr_util PROPERTIES IMPORTED_LOCATION "${_apu}/libaprutil-1.a"
        INTERFACE_LINK_LIBRARIES "lmx_apr;LMX::expat;wldap32")
    add_library(LMX::apr ALIAS lmx_apr)
    add_library(LMX::apr_util ALIAS lmx_apr_util)
    target_link_libraries(lmx_c99_all INTERFACE LMX::apr_util)
endfunction()
full_mingw_apr()
