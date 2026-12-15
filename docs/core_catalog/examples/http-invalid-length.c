#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "llhttp.h"
int main(void) {
    const char bad[]="POST / HTTP/1.1\r\nHost: local\r\nContent-Length: cats\r\n\r\n";
    const char good[]="GET / HTTP/1.1\r\nHost: local\r\n\r\n";
    llhttp_t parser; llhttp_settings_t settings;
    llhttp_settings_init(&settings); llhttp_init(&parser,HTTP_REQUEST,&settings);
    assert(llhttp_execute(&parser,bad,strlen(bad))==HPE_INVALID_CONTENT_LENGTH);
    assert(llhttp_get_errno(&parser)==HPE_INVALID_CONTENT_LENGTH);
    assert(llhttp_get_error_reason(&parser)!=NULL);
    llhttp_reset(&parser);
    assert(llhttp_execute(&parser,good,strlen(good))==HPE_OK);
    assert(llhttp_get_errno(&parser)==HPE_OK && llhttp_finish(&parser)==HPE_OK);
    puts("http-invalid-length: ok"); return 0;
}
