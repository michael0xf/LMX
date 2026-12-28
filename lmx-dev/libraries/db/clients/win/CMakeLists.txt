cmake_minimum_required(VERSION 3.26)
project(LMXWindowsClients LANGUAGES C)
if(NOT MINGW OR NOT CMAKE_SIZEOF_VOID_P EQUAL 8)
    message(FATAL_ERROR "Expected the MinGW-w64 x64 compiler")
endif()
get_filename_component(compact "${CMAKE_CURRENT_SOURCE_DIR}/../../../../../third_party/lmx_c99_compact" ABSOLUTE)
set(LMX_VENDOR_DIR "${compact}/vendor")
set(BUILD_TESTING OFF)
set(CMAKE_C_STANDARD 99)
set(CMAKE_C_STANDARD_REQUIRED ON)
set(CMAKE_C_EXTENSIONS OFF)
set(ZLIB_BUILD_TESTING OFF)
set(ZLIB_BUILD_SHARED OFF)
set(ZLIB_BUILD_STATIC ON)
set(ZLIB_INSTALL OFF)
add_subdirectory("${LMX_VENDOR_DIR}/zlib" zlib EXCLUDE_FROM_ALL)
add_library(LMX::zlib ALIAS zlibstatic)
function(lmx_c99_target target)
    set_property(TARGET ${target} PROPERTY C_STANDARD 99)
endfunction()
set(LMX_DB_OPENSSL ON)
add_library(LMX::DBCrypto STATIC IMPORTED GLOBAL)
set_target_properties(LMX::DBCrypto PROPERTIES
    IMPORTED_LOCATION "${SSL_PREFIX}/lib/libcrypto.a"
    INTERFACE_INCLUDE_DIRECTORIES "${SSL_PREFIX}/include"
    INTERFACE_LINK_LIBRARIES "ws2_32;gdi32;crypt32;advapi32;user32")
add_library(LMX::DBSSL STATIC IMPORTED GLOBAL)
set_target_properties(LMX::DBSSL PROPERTIES
    IMPORTED_LOCATION "${SSL_PREFIX}/lib/libssl.a"
    INTERFACE_INCLUDE_DIRECTORIES "${SSL_PREFIX}/include"
    INTERFACE_LINK_LIBRARIES LMX::DBCrypto)
include("${compact}/extensions/databases/cmake/MongoC.cmake")
set(client "${CMAKE_CURRENT_SOURCE_DIR}/..")
add_library(lmx_server_clients STATIC
    "${client}/clients.c" "${client}/remote.c" "${client}/write.c"
    "${client}/write_pg.c" "${client}/write_mysql.c" "${client}/write_mongo.c")
target_include_directories(lmx_server_clients PRIVATE "${LMX_VENDOR_DIR}/sqlite3"
    "${MYSQL_PREFIX}/include" "${LMX_VENDOR_DIR}/postgresql/src/interfaces/libpq"
    "${LMX_VENDOR_DIR}/postgresql/src/include")
target_link_libraries(lmx_server_clients PUBLIC LMX::mongoc LMX::bson LMX::DBSSL)
file(GENERATE OUTPUT "${CMAKE_CURRENT_BINARY_DIR}/libs" CONTENT
"$<TARGET_FILE:lmx_server_clients> ${MYSQL_PREFIX}/libtrilogy.a ${PG_PREFIX}/libpq-static.a ${PG_PREFIX}/src/common/libpgcommon_shlib.a ${PG_PREFIX}/src/port/libpgport_shlib.a ${PG_PREFIX}/src/common/libpgcommon.a ${PG_PREFIX}/src/port/libpgport.a $<TARGET_FILE:LMX::mongoc> $<TARGET_FILE:LMX::bson> $<TARGET_FILE:LMX::DBSSL> $<TARGET_FILE:LMX::DBCrypto> $<TARGET_FILE:zlibstatic> -lws2_32 -lcrypt32 -ladvapi32 -lbcrypt -lgdi32 -luser32 -ldnsapi -lsecur32 -liphlpapi -lshell32 -lwinpthread\n")
