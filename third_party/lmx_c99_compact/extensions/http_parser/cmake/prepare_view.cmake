# Same four translation inputs as the independent patch audit in prepare_view.py.
function(lmx_llhttp_view source dest)
    set(pin "${CMAKE_CURRENT_FUNCTION_LIST_DIR}/../provenance/llhttp.json")
    set_property(DIRECTORY APPEND PROPERTY CMAKE_CONFIGURE_DEPENDS "${pin}")
    file(READ "${pin}" record)
    file(MAKE_DIRECTORY "${dest}/include" "${dest}/src")
    foreach(path include/llhttp.h src/api.c src/http.c src/llhttp.c)
        set_property(DIRECTORY APPEND PROPERTY CMAKE_CONFIGURE_DEPENDS "${source}/${path}")
        file(SHA256 "${source}/${path}" hash)
        string(JSON expected GET "${record}" files "${path}")
        if(NOT hash STREQUAL expected)
            message(FATAL_ERROR "Changed pinned llhttp source: ${path}")
        endif()
        file(READ "${source}/${path}" s)
        if(path STREQUAL "include/llhttp.h")
            string(REPLACE "  void* _span_cb0;"
                "  int (*_span_cb0)(llhttp__internal_t*, const unsigned char*, const unsigned char*);" s "${s}")
        elseif(path STREQUAL "src/llhttp.c")
            string(REPLACE "             llhttp__internal_t*, const char*, const char*);"
                "             llhttp__internal_t*, const unsigned char*, const unsigned char*);" s "${s}")
            string(REPLACE "state->_span_cb0)(state, state->_span_pos0, (const char*) endp)"
                "state->_span_cb0)(state, state->_span_pos0, (const unsigned char*) endp)" s "${s}")
        elseif(path STREQUAL "src/api.c")
            string(REGEX REPLACE "(int llhttp__on_[a-z_]+\\(llhttp_t\\* s, )const char\\* p, const char\\* endp"
                "\\1const unsigned char* p, const unsigned char* endp" s "${s}")
            string(REPLACE "settings->NAME((PARSER), (START), (LEN))"
                "settings->NAME((PARSER), (const char*) (START), (LEN))" s "${s}")
        else()
            string(REGEX REPLACE "(int llhttp__(before_headers_complete|after_headers_complete|after_message_complete)\\(llhttp_t\\* parser, )const char\\* p,([ \r\n\t]+)const char\\* endp"
                "\\1const unsigned char* p,\\3const unsigned char* endp" s "${s}")
        endif()
        file(CONFIGURE OUTPUT "${dest}/${path}" CONTENT "@s@" @ONLY)
    endforeach()
endfunction()
