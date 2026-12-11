#include <assert.h>
#include <stdio.h>
#include "lwip/ip4_addr.h"
#include <string.h>

int main(void) {
    ip4_addr_t address, mask;
    char text[16];
    assert(ip4addr_aton("192.0.2.25", &address));
    assert(ip4addr_ntoa_r(&address, text, sizeof(text)) == text);
    assert(strcmp(text, "192.0.2.25") == 0);
    assert(ip4addr_aton("255.255.255.0", &mask) && ip4_addr_netmask_valid(mask.addr));
    assert(ip4addr_aton("255.0.255.0", &mask) && !ip4_addr_netmask_valid(mask.addr));
    assert(!ip4addr_aton("300.0.0.1", &address));
    puts("IPv4 preserved; /24 mask valid; broken mask rejected");
    return 0;
}
