#ifndef LMX_WWM_ADDR_H
#define LMX_WWM_ADDR_H
#ifdef _WIN32
#include <winsock2.h>
#include <ws2tcpip.h>
#ifdef __TINYC__
__declspec(dllimport) int WSAAPI inet_pton(int, const char *, void *);
#endif
#else
#include <arpa/inet.h>
#include <netdb.h>
#endif
#include <stdio.h>
#include <string.h>

/* Validate an unbracketed host. Optional output needs 256 bytes.
   4/6 = IP literal, 1 = DNS name, 0 = invalid. No URI components. */
static int lmx_wwm_host(const char *text, char *out) {
    unsigned int ip[4] = {0};
    if (!text || !*text || strlen(text) > 254) return 0;
    int family = 0;
    if (inet_pton(AF_INET, text, ip) == 1) family = AF_INET;
    else if (inet_pton(AF_INET6, text, ip) == 1) family = AF_INET6;
    if (family) {
        if (!(ip[0] | ip[1] | ip[2] | ip[3])) return 0;
#ifdef _WIN32
        if (out) strcpy(out, text);
#else
        if (out && !inet_ntop(family, ip, out, 256)) return 0;
#endif
        return family == AF_INET ? 4 : 6;
    }
    size_t n = strlen(text), offset = 0;
    if (n > 253 && !(n == 254 && text[n-1] == '.')) return 0;
    /* Exclude aliases such as 127.1 and 0x7f000001 interpreted as IPv4 by
       some resolvers. A DNS label can be numeric if another one is not. */
    int numeric = 1;
    while (offset < n) {
        const char *label = text + offset;
        size_t len = strcspn(label, ".");
        if (!len || len > 63 || label[0] == '-' || label[len-1] == '-') return 0;
        if (strspn(label, "0123456789") != len &&
            !(len > 2 && label[0] == '0' && (label[1] == 'x' || label[1] == 'X') &&
              strspn(label + 2, "0123456789abcdefABCDEF") == len - 2)) numeric = 0;
        for (size_t i = 0; i < len; ++i) {
            unsigned char c = label[i];
            if (c >= 'A' && c <= 'Z') c += 'a' - 'A';
            if (c != '-' && !(c >= 'a' && c <= 'z') && !(c >= '0' && c <= '9')) return 0;
            if (out) out[offset+i] = (char)c;
        }
        offset += len;
        if (offset < n) {
            if (out) out[offset] = '.';
            ++offset;
        }
    }
    if (out) out[n] = 0;
    return numeric ? 0 : 1;
}

/* Keep the OS-provided sockaddr (including Darwin's length byte) until
   freeaddrinfo. Winsock is initialised by the caller. */
typedef struct addrinfo LmxWwmAddress;

static LmxWwmAddress *lmx_wwm_resolve(const char *host, int port) {
    LmxWwmAddress hints, *list = NULL;
    char service[6];
    if (port < 1 || port > 65535) return NULL;
    snprintf(service, sizeof service, "%d", port);
    memset(&hints, 0, sizeof hints);
    hints.ai_family = AF_UNSPEC;
    hints.ai_socktype = SOCK_STREAM;
#ifdef AI_NUMERICSERV
    hints.ai_flags = AI_NUMERICSERV;
#endif
    return getaddrinfo(host, service, &hints, &list) ? NULL : list;
}

static int lmx_wwm_destination(const LmxWwmAddress *item) {
    if (item->ai_family == AF_INET)
        return ((const struct sockaddr_in *)item->ai_addr)->sin_addr.s_addr != INADDR_ANY;
    if (item->ai_family == AF_INET6) {
        static const unsigned char zero[16];
        return memcmp(&((const struct sockaddr_in6 *)item->ai_addr)->sin6_addr,zero,16)!=0;
    }
    return 0;
}
#endif
