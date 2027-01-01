# The Win64 Commander already has a Winsock port of Trilogy and a complete
# PostgreSQL frontend. Build both with this image's OpenSSL headers and ABI.
get_filename_component(_clients "${CMAKE_CURRENT_LIST_DIR}/../../../lmx-dev/libraries/db/clients" ABSOLUTE)
get_target_property(_compact lmx_c99_all SOURCE_DIR)
get_target_property(_openssl lmx_ssl BINARY_DIR)
set(_db "${CMAKE_BINARY_DIR}/win-db")
set(_tls "${_db}/tls")
set(_pg "${_db}/pg")
set(_mysql "${_db}/mysql")
file(MAKE_DIRECTORY "${_tls}/lib" "${_mysql}/include")
file(COPY "${_compact}/vendor/openssl/include/openssl" DESTINATION "${_tls}/include")
configure_file("${_openssl}/include/openssl/configuration.h" "${_tls}/include/openssl/configuration.h" COPYONLY)

set(_env "${CMAKE_COMMAND}" -E env "CC=${CMAKE_C_COMPILER}" "AR=${CMAKE_AR}")
add_custom_command(OUTPUT "${_db}/liblmx_db_trilogy.a"
    COMMAND ${_env} sh "${_clients}/win/trilogy.sh" "${_mysql}" "${_tls}"
    COMMAND "${CMAKE_COMMAND}" -E copy "${_mysql}/libtrilogy.a" "${_db}/liblmx_db_trilogy.a"
    DEPENDS "${_clients}/win/trilogy.sh" "${_clients}/win/trilogy_winsock.h"
    VERBATIM)
# Use every frontend object, plus the support routines it references.
# Neither the DLL import stubs nor the host's PostgreSQL are static code.
add_custom_command(OUTPUT "${_db}/liblmx_pq.a"
    COMMAND "${CMAKE_COMMAND}" -E copy "$<TARGET_FILE:lmx_ssl>" "$<TARGET_FILE:lmx_crypto>" "${_tls}/lib"
    COMMAND ${_env} sh "${_clients}/win/postgresql.sh" "${_pg}" "${_tls}"
    COMMAND "${CMAKE_LINKER}" -r -o "${_pg}/client.o"
        --whole-archive "${_pg}/libpq-static.a" --no-whole-archive
        --start-group "${_pg}/src/common/libpgcommon_shlib.a" "${_pg}/src/port/libpgport_shlib.a"
        "${_pg}/src/common/libpgcommon.a" "${_pg}/src/port/libpgport.a" --end-group
    COMMAND "${CMAKE_AR}" rcs "${_db}/liblmx_pq.a" "${_pg}/client.o"
    DEPENDS lmx_ssl lmx_crypto "${_clients}/win/postgresql.sh"
    VERBATIM)
foreach(_name db_trilogy pq)
    add_custom_target(win_${_name}_build DEPENDS "${_db}/liblmx_${_name}.a")
    add_library(win_${_name} STATIC IMPORTED GLOBAL)
    set_target_properties(win_${_name} PROPERTIES IMPORTED_LOCATION "${_db}/liblmx_${_name}.a")
    add_dependencies(win_${_name} win_${_name}_build)
    target_link_libraries(lmx_c99_all INTERFACE win_${_name})
endforeach()
target_link_libraries(lmx_c99_all INTERFACE ws2_32 crypt32 advapi32 bcrypt gdi32 user32
    dnsapi secur32 iphlpapi shell32 winpthread)
add_library(win_clients OBJECT EXCLUDE_FROM_ALL
    "${_clients}/clients.c" "${_clients}/remote.c" "${_clients}/write.c"
    "${_clients}/write_pg.c" "${_clients}/write_mysql.c" "${_clients}/write_mongo.c")
set_target_properties(win_clients PROPERTIES C_STANDARD 99 C_STANDARD_REQUIRED ON C_EXTENSIONS OFF)
add_dependencies(win_clients win_db_trilogy_build win_pq_build)
target_include_directories(win_clients PRIVATE "${_compact}/vendor/sqlite3"
    "${_mysql}/include" "${_compact}/vendor/postgresql/src/interfaces/libpq"
    "${_compact}/vendor/postgresql/src/include")
target_link_libraries(win_clients PRIVATE LMX::mongoc LMX::bson LMX::DBSSL)
file(GENERATE OUTPUT "${CMAKE_BINARY_DIR}/win-clients.txt"
    CONTENT "$<JOIN:$<TARGET_OBJECTS:win_clients>,\n>\n")
