#include "common.h"
#include "fast_obj/fast_obj.h"

int main(void)
{
    char obj[] = "v 0 0 0\nv 1 0 0\nv 0 1 0\nf 1 2 3\n";
    CHECK(save("mesh.obj", obj, sizeof obj - 1));
    fastObjMesh *m = fast_obj_read("mesh.obj");
    CHECK(m);
    printf("%u", m->position_count);
    fast_obj_destroy(m);
    return 0;
}
