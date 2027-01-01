# Build the same server-client entry points as Commander on desktop. Use
# the NDK-built drivers from this link, including their generated headers.
get_filename_component(_android_clients
    "${CMAKE_CURRENT_LIST_DIR}/../../lmx-dev/libraries/db/clients" ABSOLUTE)
foreach(_client IN ITEMS clients remote write write_pg write_mysql write_mongo)
    target_sources(lmx_partial_ports PRIVATE "${_android_clients}/${_client}.c")
endforeach()
target_include_directories(lmx_partial_ports PRIVATE
    "${CMAKE_CURRENT_LIST_DIR}/../../third_party/lmx_c99_compact/vendor/sqlite3")
target_link_libraries(lmx_partial_ports PRIVATE
    LMX::mysql LMX::pq LMX::mongoc LMX::bson LMX::zlib)
