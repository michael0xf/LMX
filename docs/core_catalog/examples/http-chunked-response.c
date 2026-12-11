#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "llhttp.h"
int main(void) {
    const char message[]="HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\n\r\n4\r\nWiki\r\n5\r\npedia\r\n0\r\n\r\n";
    llhttp_t parser; llhttp_settings_t settings; size_t i;
    llhttp_settings_init(&settings); llhttp_init(&parser,HTTP_RESPONSE,&settings);
    for(i=0;i<strlen(message);++i) assert(llhttp_execute(&parser,message+i,1)==HPE_OK);
    assert(llhttp_get_status_code(&parser)==200);
    {
        const char next[]="HTTP/1.1 204 No Content\r\n\r\n";
        assert(llhttp_execute(&parser,next,sizeof next-1)==HPE_OK);
        assert(llhttp_get_status_code(&parser)==204);
    }
    assert(llhttp_finish(&parser)==HPE_OK);
    puts("http-chunked-response: ok"); return 0;
}
