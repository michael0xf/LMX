cmake_minimum_required(VERSION 3.26)
project(LMXServerClients LANGUAGES C)
# Cross builds use the same C compiler wrapper for CMake and configure.
# A target runner is required for feature checks. Never infer the ABI from uname.
set(LMX_DB_POSIX_HOST "")
if(CMAKE_CROSSCOMPILING)
    if(NOT LINUX OR NOT CMAKE_CROSSCOMPILING_EMULATOR OR NOT CMAKE_TOOLCHAIN_FILE)
        message(FATAL_ERROR "Cross builds of the database clients require a Linux toolchain and emulator")
    endif()
    execute_process(COMMAND "${CMAKE_C_COMPILER}" -dumpmachine
        OUTPUT_VARIABLE LMX_DB_POSIX_HOST OUTPUT_STRIP_TRAILING_WHITESPACE
        COMMAND_ERROR_IS_FATAL ANY)
    if(NOT LMX_DB_POSIX_HOST MATCHES "^${CMAKE_SYSTEM_PROCESSOR}(-[^-]+)?-linux-(musl|gnu)$")
        message(FATAL_ERROR "Unexpected Linux database compiler target: ${LMX_DB_POSIX_HOST}")
    endif()
elseif(NOT UNIX)
    message(FATAL_ERROR "The POSIX clients require Linux or macOS")
endif()
get_filename_component(compact "${CMAKE_CURRENT_SOURCE_DIR}/../../../../third_party/lmx_c99_compact" ABSOLUTE)
set(LMX_VENDOR_DIR "${compact}/vendor")
set(BUILD_TESTING OFF)
set(LMX_STRICT_C99 ON)
set(CMAKE_C_STANDARD 99)
set(CMAKE_C_STANDARD_REQUIRED ON)
set(CMAKE_C_EXTENSIONS OFF)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)
set(LMX_DB_OPENSSL ON)
set(LMX_WITH_MYSQL ON)
option(LMX_DB_CARES "Resolve MongoDB SRV/TXT using bundled c-ares" "${LINUX}")
find_package(Threads REQUIRED)
if(LINUX)
    # Use the same C99 conversions as the distributed Linux executables.
    set(LMX_C99_PREINCLUDE "${compact}/cmake/linux-c99.h")
endif()
include("${compact}/cmake/BundledOpenSSL.cmake")
function(lmx_c99_target target)
    get_target_property(kind ${target} TYPE)
    if(NOT kind STREQUAL "INTERFACE_LIBRARY")
        target_compile_options(${target} PRIVATE -pedantic-errors)
    endif()
endfunction()

# Use a separate result from any previous system-SDK build.
include(CheckCSourceCompiles)
set(CMAKE_REQUIRED_LIBRARIES LMX::DBSSL LMX::DBCrypto)
check_c_source_compiles([=[
    #include <openssl/ssl.h>
    #include <openssl/opensslv.h>
    #if OPENSSL_VERSION_MAJOR != 3
    #error Expected OpenSSL 3
    #endif
    int main(void) {
        SSL_CTX *ctx = SSL_CTX_new(TLS_client_method());
        SSL_CTX_free(ctx);
        return OpenSSL_version_num() == 0;
    }
]=] LMX_DB_SSL_LINKS)
unset(CMAKE_REQUIRED_LIBRARIES)
if(NOT LMX_DB_SSL_LINKS)
    message(FATAL_ERROR "Bundled OpenSSL 3 link failed")
endif()

set(ZLIB_BUILD_TESTING OFF)
set(ZLIB_BUILD_SHARED OFF)
set(ZLIB_BUILD_STATIC ON)
set(ZLIB_INSTALL OFF)
add_subdirectory("${LMX_VENDOR_DIR}/zlib" zlib EXCLUDE_FROM_ALL)
add_library(LMX::zlib ALIAS zlibstatic)
if(LMX_DB_CARES)
    if(LINUX)
        # glibc added arc4random_buf in 2.36. Use getrandom (2.25)
        # or the same /dev/urandom path as older build hosts.
        set(HAVE_ARC4RANDOM_BUF 0)
    endif()
    set(CARES_STATIC ON CACHE BOOL "Embedded DNS resolver" FORCE)
    set(CARES_THREADS ON CACHE BOOL "Enable c-ares event thread" FORCE)
    foreach(flag SHARED INSTALL BUILD_TESTS BUILD_CONTAINER_TESTS BUILD_TOOLS)
        set(CARES_${flag} OFF CACHE BOOL "Static library only" FORCE)
    endforeach()
    add_subdirectory("${LMX_VENDOR_DIR}/cares" cares EXCLUDE_FROM_ALL)
    set_target_properties(c-ares PROPERTIES C_STANDARD 99 C_STANDARD_REQUIRED YES C_EXTENSIONS NO)
    lmx_c99_target(c-ares)
    if(LINUX)
        # Only this c-ares translation unit calls strtoul under _GNU_SOURCE.
        set_property(SOURCE "${LMX_VENDOR_DIR}/cares/src/lib/str/ares_str.c"
            TARGET_DIRECTORY c-ares APPEND PROPERTY COMPILE_OPTIONS "-include" "${LMX_C99_PREINCLUDE}")
    endif()
    add_library(LMX::cares ALIAS c-ares)
endif()
foreach(group mysql databases postgresql)
    add_subdirectory("${compact}/extensions/${group}" "${group}" EXCLUDE_FROM_ALL)
endforeach()
add_library(lmx_server_clients STATIC clients.c remote.c write.c write_pg.c write_mysql.c write_mongo.c)
target_include_directories(lmx_server_clients PRIVATE "${LMX_VENDOR_DIR}/sqlite3")
lmx_c99_target(lmx_server_clients)
target_link_libraries(lmx_server_clients PUBLIC LMX::mysql LMX::pq LMX::mongoc LMX::bson LMX::zlib)
target_include_directories(lmx_server_clients PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")

# Publish the exact archive paths in dependency order for the Tool's C linker.
set(link_tail "-lm -pthread")
if(LMX_DB_CARES)
    string(PREPEND link_tail "$<TARGET_FILE:LMX::cares> ")
else()
    string(PREPEND link_tail "-lresolv ")
endif()
if(NOT APPLE)
    string(APPEND link_tail " -ldl")
endif()
file(GENERATE OUTPUT "${CMAKE_CURRENT_BINARY_DIR}/libs" CONTENT
"$<TARGET_FILE:lmx_server_clients> $<TARGET_FILE:LMX::mysql> $<TARGET_FILE:LMX::pq> $<TARGET_FILE:LMX::mongoc> $<TARGET_FILE:LMX::bson> $<TARGET_FILE:LMX::DBSSL> $<TARGET_FILE:LMX::DBCrypto> $<TARGET_FILE:zlibstatic> ${link_tail}\n")
