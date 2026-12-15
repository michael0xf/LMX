#ifndef MORE_SYSTEMS_CAN_CALLBACKS_H
#define MORE_SYSTEMS_CAN_CALLBACKS_H
#include <assert.h>
#include <stdlib.h>
#include <string.h>
#include "canard.h"
typedef struct {
    size_t allocations, count, size;
    unsigned char bytes[8];
} more_systems_can_bus;
static void *more_systems_can_alloc(canard_mem_t memory, size_t size) {
    more_systems_can_bus *bus = memory.context;
    void *result = malloc(size);
    if (result) ++bus->allocations;
    return result;
}
static void more_systems_can_free(canard_mem_t memory, size_t size, void *pointer) {
    more_systems_can_bus *bus = memory.context;
    (void)size;
    if (pointer) { assert(bus->allocations > 0); --bus->allocations; free(pointer); }
}
static canard_us_t more_systems_can_now(const canard_t *node) { (void)node; return 1000; }
static bool more_systems_can_send(canard_t *node, void *context, canard_us_t deadline,
    uint_least8_t interface_index, bool fd, uint32_t id, canard_bytes_t data) {
    more_systems_can_bus *bus = node->user_context;
    (void)context; (void)deadline; (void)id;
    assert(interface_index == 0 && !fd && data.size <= sizeof(bus->bytes));
    memcpy(bus->bytes, data.data, data.size);
    bus->size = data.size;
    ++bus->count;
    return true;
}
#endif
