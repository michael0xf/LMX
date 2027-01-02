/* A local service table in place of /etc/services. Other services are
 * addressed by number as in the normal c-ares numeric fallback. */
#include <netdb.h>
#include <arpa/inet.h>
#include <string.h>

static struct servent *find_service(const char *name, int port, const char *proto)
{
    static const struct { char *name, *proto; unsigned short number; } services[] = {
        {"domain", "udp", 53}, {"domain", "tcp", 53}, {"http", "tcp", 80},
        {"https", "tcp", 443}, {"https", "udp", 443}, {"ssh", "tcp", 22},
        {"ntp", "udp", 123}, {"smtp", "tcp", 25}, {"imap", "tcp", 143},
        {"imaps", "tcp", 993}, {"postgresql", "tcp", 5432}, {"mysql", "tcp", 3306}
    };
    static struct servent result;
    for (size_t i = 0; i < sizeof(services) / sizeof(*services); i++) {
        if (proto && strcmp(proto, services[i].proto)) continue;
        if (name ? strcmp(name, services[i].name) : port != htons(services[i].number)) continue;
        result.s_name = services[i].name;
        result.s_proto = services[i].proto;
        result.s_port = htons(services[i].number);
        return &result;
    }
    return NULL;
}
#define getservbyname(name, proto) find_service((name), 0, (proto))
#define getservbyport(port, proto) find_service(NULL, (port), (proto))
