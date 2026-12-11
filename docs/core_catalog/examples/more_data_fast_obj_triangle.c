#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "fast_obj.h"

int main(void)
{
    const char obj[] = "v 0 0 0\nv 2 0 0\nv 0 3 0\nf 1 2 3\n";
    FILE *file = fopen("triangle.obj", "wb");
    fastObjMesh *mesh;
    assert(file != NULL);
    assert(fwrite(obj, 1, strlen(obj), file) == strlen(obj));
    assert(fclose(file) == 0);
    mesh = fast_obj_read("triangle.obj");
    assert(mesh != NULL && mesh->face_count == 1 && mesh->face_vertices[0] == 3);
    assert(mesh->indices[0].p == 1 && mesh->indices[1].p == 2 && mesh->indices[2].p == 3);
    assert(mesh->positions[6] == 2 && mesh->positions[10] == 3);
    fast_obj_destroy(mesh);
    assert(remove("triangle.obj") == 0);
    puts("triangle: 3 vertices, 1 face");
    return 0;
}
