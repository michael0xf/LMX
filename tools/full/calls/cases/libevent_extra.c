#include "common.h"
struct evhttp_uri;
extern struct evhttp_uri *evhttp_uri_parse(const char *);
extern const char *evhttp_uri_get_scheme(const struct evhttp_uri *);
extern const char *evhttp_uri_get_host(const struct evhttp_uri *);
extern int evhttp_uri_get_port(const struct evhttp_uri *);
extern const char *evhttp_uri_get_path(const struct evhttp_uri *);
extern const char *evhttp_uri_get_query(const struct evhttp_uri *);
extern void evhttp_uri_free(struct evhttp_uri *);

int main(void)
{
    struct evhttp_uri *u = evhttp_uri_parse("https://example.net:8443/docs?q=42");
    CHECK(u);
    printf("%s %s %d %s %s", evhttp_uri_get_scheme(u), evhttp_uri_get_host(u),
           evhttp_uri_get_port(u), evhttp_uri_get_path(u), evhttp_uri_get_query(u));
    evhttp_uri_free(u);
    return 0;
}
