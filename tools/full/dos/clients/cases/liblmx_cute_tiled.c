#include "common.h"
typedef struct cute_tiled_chunk_t cute_tiled_chunk_t;
#include "cute_headers/cute_tiled.h"

int main(void)
{
    const char s[] = "{\"type\":\"map\",\"width\":1,\"height\":1,\"tilewidth\":8,\"tileheight\":8,"
                     "\"layers\":[]}";
    cute_tiled_map_t *m = cute_tiled_load_map_from_memory(s, sizeof s - 1, 0);
    CHECK(m);
    printf("%d %d %d %d", m->width, m->height, m->tilewidth, m->tileheight);
    cute_tiled_free_map(m);
    return 0;
}
