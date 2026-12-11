#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "llhttp.h"
int main(void) {
    const char first[]="GET /status HTTP/1.1\r\nHo";
    const char second[]="st: localhost\r\n\r\n";
    llhttp_t parser; llhttp_settings_t settings;
    llhttp_settings_init(&settings); llhttp_init(&parser,HTTP_REQUEST,&settings);
    assert(llhttp_execute(&parser,first,strlen(first))==HPE_OK);
    assert(llhttp_execute(&parser,second,strlen(second))==HPE_OK);
    assert(llhttp_get_method(&parser)==HTTP_GET);
    assert(llhttp_get_http_major(&parser)==1 && llhttp_get_http_minor(&parser)==1);
    assert(llhttp_finish(&parser)==HPE_OK);
    puts("http-request-in-pieces: ok"); return 0;
}
