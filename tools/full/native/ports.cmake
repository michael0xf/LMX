# These are the extra translation units from the December size experiment.
# Keep them separate so the audit can check their symbols as well as archives.
get_filename_component(_full_root "${CMAKE_CURRENT_LIST_DIR}/../../.." ABSOLUTE)
set(_full_clients "${_full_root}/lmx-dev/libraries/db/clients")
set(_full_compact "${_full_root}/third_party/lmx_c99_compact")
add_library(lmx_full_ports OBJECT EXCLUDE_FROM_ALL
    "${CMAKE_CURRENT_LIST_DIR}/fatfs.c"
    "${CMAKE_CURRENT_LIST_DIR}/lwip.c"
    "${CMAKE_CURRENT_LIST_DIR}/mint.c"
    "${CMAKE_CURRENT_LIST_DIR}/utensil.c"
    "${_full_compact}/src/stb/stb_leakcheck.c"
    "${_full_clients}/clients.c"
    "${_full_clients}/remote.c"
    "${_full_clients}/write.c"
    "${_full_clients}/write_pg.c"
    "${_full_clients}/write_mysql.c"
    "${_full_clients}/write_mongo.c")
set_target_properties(lmx_full_ports PROPERTIES
    POSITION_INDEPENDENT_CODE ON C_STANDARD 99 C_STANDARD_REQUIRED ON C_EXTENSIONS OFF)
if(APPLE)
    target_compile_definitions(lmx_full_ports PRIVATE _DARWIN_C_SOURCE)
else()
    target_compile_definitions(lmx_full_ports PRIVATE _DEFAULT_SOURCE)
endif()
target_include_directories(lmx_full_ports PRIVATE "${_full_compact}/vendor/sqlite3")
target_link_libraries(lmx_full_ports PRIVATE LMX::mysql LMX::pq LMX::mongoc LMX::bson
    LMX::zlib LMX::fatfs LMX::sodium LMX::mint LMX::utensil LMX::stb_headers)
file(GENERATE OUTPUT "${CMAKE_BINARY_DIR}/native/ports.txt"
    CONTENT "$<JOIN:$<TARGET_OBJECTS:lmx_full_ports>,\n>\n")
