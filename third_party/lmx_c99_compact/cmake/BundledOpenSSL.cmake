# Both libmongoc and PostgreSQL link real probes before their normal build.
# Install once per build tree, into a private prefix. Keep the nested CMake
# cache and object files so a repeat configure only builds changed inputs.
include_guard(GLOBAL)

function(_lmx_db_openssl)
    if((CMAKE_CROSSCOMPILING AND NOT LMX_DB_POSIX_HOST) OR NOT CMAKE_SYSTEM_NAME MATCHES "^(Linux|Darwin)$")
        message(FATAL_ERROR "Bundled TLS for database clients requires a supported Linux or macOS toolchain")
    endif()
    set(source "${LMX_VENDOR_DIR}/openssl")
    set(build "${CMAKE_BINARY_DIR}/lmx-openssl")
    set(prefix "${build}/stage")
    if(NOT EXISTS "${source}/CMakeLists.txt")
        message(FATAL_ERROR "Missing bundled OpenSSL sources: ${source}")
    endif()
    set(args -S "${source}" -B "${build}" -G "${CMAKE_GENERATOR}"
        "-DCMAKE_INSTALL_PREFIX:PATH=${prefix}" -DCMAKE_INSTALL_LIBDIR=lib
        -DCMAKE_BUILD_TYPE=Release -DCMAKE_POSITION_INDEPENDENT_CODE=ON -DBUILD_TESTING=OFF)
    list(APPEND args "-DLMX_C99_PREINCLUDE:FILEPATH=${LMX_C99_PREINCLUDE}")
    if(CMAKE_CROSSCOMPILING)
        list(APPEND args "-DCMAKE_TOOLCHAIN_FILE:FILEPATH=${CMAKE_TOOLCHAIN_FILE}")
    endif()
    foreach(key CMAKE_C_COMPILER CMAKE_C_COMPILER_ARG1 CMAKE_C_COMPILER_TARGET
                CMAKE_AR CMAKE_RANLIB CMAKE_MAKE_PROGRAM CMAKE_SYSROOT
                CMAKE_OSX_SYSROOT CMAKE_OSX_DEPLOYMENT_TARGET CMAKE_OSX_ARCHITECTURES)
        if(DEFINED ${key} AND NOT "${${key}}" STREQUAL "")
            string(REPLACE ";" "\\;" value "${${key}}")
            list(APPEND args "-D${key}=${value}")
        endif()
    endforeach()
    set(jobs "$ENV{LMX_DB_JOBS}")
    if(NOT jobs)
        set(jobs 2)
    endif()
    message(STATUS "Preparing bundled OpenSSL in ${prefix}")
    # The generated build already tracks OpenSSL's CMake files and C
    # dependencies. Reconfigure explicitly only when our arguments change.
    string(SHA256 profile "${args}")
    set(stamp "${build}/lmx-profile")
    if(EXISTS "${build}/CMakeCache.txt" AND EXISTS "${stamp}")
        file(READ "${stamp}" previous)
    endif()
    if(NOT profile STREQUAL previous)
        execute_process(COMMAND "${CMAKE_COMMAND}" ${args} COMMAND_ERROR_IS_FATAL ANY)
        file(WRITE "${stamp}" "${profile}")
    endif()
    execute_process(COMMAND "${CMAKE_COMMAND}" --build "${build}" --config Release
        --target install --parallel "${jobs}" RESULT_VARIABLE result OUTPUT_VARIABLE log)
    if(NOT result EQUAL 0)
        message(FATAL_ERROR "Bundled OpenSSL build failed:\n${log}")
    endif()
    foreach(path lib/libssl.a lib/libcrypto.a include/openssl/configuration.h
                 include/openssl/ssl.h include/openssl/crypto.h include/openssl/opensslv.h)
        if(NOT EXISTS "${prefix}/${path}")
            message(FATAL_ERROR "Incomplete bundled OpenSSL installation: ${prefix}/${path}")
        endif()
    endforeach()

    # Project-specific imported targets keep a parent's OpenSSL::SSL and
    # CMake's platform SDK search out of the nested clients and try_compile.
    find_package(Threads REQUIRED)
    add_library(LMX::DBCrypto STATIC IMPORTED GLOBAL)
    set_target_properties(LMX::DBCrypto PROPERTIES
        IMPORTED_LOCATION "${prefix}/lib/libcrypto.a"
        INTERFACE_INCLUDE_DIRECTORIES "${prefix}/include"
        INTERFACE_LINK_LIBRARIES "${CMAKE_THREAD_LIBS_INIT};${CMAKE_DL_LIBS}")
    add_library(LMX::DBSSL STATIC IMPORTED GLOBAL)
    set_target_properties(LMX::DBSSL PROPERTIES
        IMPORTED_LOCATION "${prefix}/lib/libssl.a"
        INTERFACE_INCLUDE_DIRECTORIES "${prefix}/include"
        INTERFACE_LINK_LIBRARIES LMX::DBCrypto)
endfunction()

_lmx_db_openssl()
