#include "common.h"
#include "enet/enet.h"

int main(void)
{
    ENetPacket *p = enet_packet_create("1234", 4, 0);
    CHECK(p && !enet_packet_resize(p, 9));
    memcpy(p->data + 4, "56789", 5);
    hex(p->data, p->dataLength);
    enet_packet_destroy(p);
    return 0;
}
