#include <assert.h>
#include <stdio.h>
#include "cute_c2.h"

int main(void) {
    c2Circle a = {{0, 0}, 1}, b = {{1.5f, 0}, 1};
    c2Manifold contact;
    assert(c2CircletoCircle(a, b));
    c2CircletoCircleManifold(a, b, &contact);
    assert(contact.count == 1 && contact.depths[0] > 0.49999f && contact.depths[0] < 0.50001f);
    assert(contact.n.x > 0.99999f && contact.n.x < 1.00001f && contact.n.y == 0);
    b.p.x = 3;
    assert(!c2CircletoCircle(a, b));
    puts("circle penetration = 0.5; moved circles are disjoint");
    return 0;
}
