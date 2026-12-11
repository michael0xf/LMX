#include <assert.h>
#include <stdio.h>
#include "more_systems_can_callbacks.h"

int main(void) {
    more_systems_can_bus bus = {0};
    canard_mem_vtable_t allocator = {more_systems_can_free, more_systems_can_alloc};
    canard_mem_t memory = {&allocator, &bus};
    canard_mem_set_t resources = {memory,memory,memory,memory,memory};
    canard_vtable_t callbacks = {more_systems_can_now, more_systems_can_send, NULL};
    canard_t node;
    assert(canard_new(&node, &callbacks, resources, 1, 8, 123, 0));
    node.user_context = &bus;
    node.tx.fd = false;
    assert(canard_set_node_id(&node, 11));
    const unsigned char payload[] = {10,20,30};
    canard_bytes_chain_t data = {{3,payload},NULL};
    assert(canard_publish_13b(&node, 2000, 1, canard_prio_nominal, 123, 7, data, NULL));
    assert(canard_pending_ifaces(&node) == 1);
    canard_poll(&node, 1);
    assert(canard_pending_ifaces(&node) == 0 && bus.count == 1 && bus.size == 4);
    assert(memcmp(bus.bytes, payload, 3) == 0 && bus.bytes[3] == 0xe7);
    canard_destroy(&node);
    assert(bus.allocations == 0);
    puts("CAN frame: 0A 14 1E E7; queue drained");
    return 0;
}
