#ifndef LMX_COMMANDER_WASI_UN_H
#define LMX_COMMANDER_WASI_UN_H
#include <sys/socket.h>
/* Unlike the WASI family-only record, the local API needs a pathname. */
struct sockaddr_un {
    sa_family_t sun_family;
    char sun_path[108];
};
#endif
