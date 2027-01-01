cmake_minimum_required(VERSION 3.26)

# The component can be built and tested without configuring the rest of the archive.
if(CMAKE_SOURCE_DIR STREQUAL CMAKE_CURRENT_SOURCE_DIR)
    project(LMX_MySQL LANGUAGES C)
    include(CTest)
    get_filename_component(LMX_VENDOR_DIR "${CMAKE_CURRENT_SOURCE_DIR}/../../vendor" ABSOLUTE)
    function(lmx_c99_target target)
        set_target_properties(${target} PROPERTIES C_STANDARD 99 C_STANDARD_REQUIRED YES C_EXTENSIONS NO)
        if(CMAKE_C_COMPILER_ID MATCHES "GNU|Clang")
            target_compile_options(${target} PRIVATE -pedantic-errors)
        endif()
    endfunction()
endif()

# Direct consumers require the client unless they explicitly select AUTO or OFF.
if(NOT DEFINED LMX_WITH_MYSQL)
    set(LMX_WITH_MYSQL ON)
endif()
if(LMX_WITH_MYSQL STREQUAL "OFF")
    return()
elseif(NOT LMX_WITH_MYSQL MATCHES "^(AUTO|ON)$")
    message(FATAL_ERROR "LMX_WITH_MYSQL must be AUTO, ON or OFF")
endif()

# AUTO must also skip targets for which the bundled kit has no ABI profile.
string(TOLOWER "${CMAKE_SYSTEM_PROCESSOR}" _mysql_cpu)
if(NOT CMAKE_SYSTEM_NAME MATCHES "^(Linux|Darwin)$" OR (CMAKE_CROSSCOMPILING AND NOT LMX_DB_POSIX_HOST)
   OR NOT CMAKE_SIZEOF_VOID_P EQUAL 8 OR NOT CMAKE_C_BYTE_ORDER STREQUAL "LITTLE_ENDIAN"
   OR (LINUX AND NOT _mysql_cpu MATCHES "^(x86_64|amd64|aarch64|arm64|riscv64)$"))
    if(LMX_WITH_MYSQL STREQUAL "ON")
        message(FATAL_ERROR "LMX::mysql requires a supported Linux or macOS OpenSSL profile")
    endif()
    message(STATUS "LMX::mysql skipped: no bundled TLS profile for this target")
    return()
endif()

if(NOT TARGET LMX::DBSSL OR NOT TARGET LMX::DBCrypto)
    include("${CMAKE_CURRENT_LIST_DIR}/../../cmake/BundledOpenSSL.cmake")
endif()

set(_trilogy "${LMX_VENDOR_DIR}/trilogy")
set(_sources blocking.c buffer.c builder.c charset.c client.c error.c
             packet_parser.c protocol.c reader.c socket.c)
list(TRANSFORM _sources PREPEND "${_trilogy}/src/")
add_library(lmx_db_trilogy STATIC ${_sources})
lmx_c99_target(lmx_db_trilogy)
target_compile_definitions(lmx_db_trilogy PRIVATE _POSIX_C_SOURCE=200809L)
if(APPLE)
    # Darwin hides AF_LOCAL, used by Trilogy, in the strict POSIX profile.
    target_compile_definitions(lmx_db_trilogy PRIVATE _DARWIN_C_SOURCE)
endif()
target_include_directories(lmx_db_trilogy PUBLIC "${_trilogy}/inc")
target_link_libraries(lmx_db_trilogy PUBLIC LMX::DBSSL LMX::DBCrypto)
add_library(LMX::trilogy ALIAS lmx_db_trilogy)
add_library(LMX::mysql ALIAS lmx_db_trilogy)

if(BUILD_TESTING OR LMX_ARCHIVE_VERIFY)
    add_executable(lmx_mysql_smoke tests/offline.c)
    lmx_c99_target(lmx_mysql_smoke)
    target_link_libraries(lmx_mysql_smoke PRIVATE LMX::mysql)
    add_test(NAME mysql_trilogy COMMAND lmx_mysql_smoke)
    set_tests_properties(mysql_trilogy PROPERTIES TIMEOUT 10)
endif()
