#include "common.h"
#include "event2/http.h"

int main(void)
{
    struct evhttp_uri *u = evhttp_uri_parse("https://example.net:8443/docs?q=42");
    CHECK(u);
    printf("%s %s %d %s %s", evhttp_uri_get_scheme(u), evhttp_uri_get_host(u),
           evhttp_uri_get_port(u), evhttp_uri_get_path(u), evhttp_uri_get_query(u));
    evhttp_uri_free(u);
    return 0;
}
