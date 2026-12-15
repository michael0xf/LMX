#include <assert.h>
#include <stdio.h>
#include "enet/enet.h"
#include <string.h>

int main(void) {
    const unsigned char first[] = {1,2,3,4};
    ENetPacket *packet = enet_packet_create(first, 4, ENET_PACKET_FLAG_RELIABLE);
    assert(packet && packet->dataLength == 4);
    assert(enet_packet_resize(packet, 6) == 0);
    assert(packet->dataLength == 6 && memcmp(packet->data, first, 4) == 0);
    packet->data[4] = 5;
    packet->data[5] = 6;
    assert(packet->data[0] == 1 && packet->data[5] == 6);
    assert(packet->flags & ENET_PACKET_FLAG_RELIABLE);
    enet_packet_destroy(packet);
    puts("ENet packet: 6 bytes, reliable flag preserved");
    return 0;
}
