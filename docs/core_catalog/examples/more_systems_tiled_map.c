#include <assert.h>
#include <stdio.h>
#include "cute_tiled.h"
#include <string.h>

int main(void) {
    const char json[] = "{\"height\":1,\"width\":2,\"infinite\":false,\"orientation\":\"orthogonal\",\"tileheight\":16,\"tilewidth\":16,\"type\":\"map\",\"layers\":[{\"data\":[1,2],\"height\":1,\"width\":2,\"name\":\"ground\",\"opacity\":1,\"type\":\"tilelayer\",\"visible\":true,\"x\":0,\"y\":0}],\"tilesets\":[]}";
    cute_tiled_map_t *map = cute_tiled_load_map_from_memory(json, (int)strlen(json), NULL);
    assert(map && map->width == 2 && map->height == 1);
    assert(map->tilewidth == 16 && map->tileheight == 16);
    assert(map->layers && map->layers->data_count == 2);
    assert(map->layers->data[0] == 1 && map->layers->data[1] == 2);
    cute_tiled_free_map(map);
    puts("Tiled: 2x1 cells, tile IDs 1 and 2");
    return 0;
}
