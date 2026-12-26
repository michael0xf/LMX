#ifndef LMX_TREE_RELAY_H
#define LMX_TREE_RELAY_H
#include <stdint.h>
#include <port_tree_async.h>
#include <dyad.h>

/* Owned by the event loop. The I/O worker receives only a copy of a
   sealed frame and the configured endpoint. */
typedef struct {
    void *transfer, *link;
    unsigned char *keys, *replyKey;
    unsigned char incoming[72], outgoing[72];
    char *packet;
    int phase;
    uint64_t deadline;
} LmxTreeRelay;
#endif
