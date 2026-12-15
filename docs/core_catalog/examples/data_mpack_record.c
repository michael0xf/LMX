#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "mpack.h"
int main(void)
{
    mpack_writer_t writer;
    mpack_tree_t tree;
    mpack_node_t root, name;
    char *data = NULL;
    size_t bytes = 0;
    mpack_writer_init_growable(&writer, &data, &bytes);
    mpack_start_map(&writer, 2);
    mpack_write_cstr(&writer, "name");
    mpack_write_cstr(&writer, "Ada");
    mpack_write_cstr(&writer, "retries");
    mpack_write_u32(&writer, 4);
    mpack_finish_map(&writer);
    assert(mpack_writer_destroy(&writer) == mpack_ok);
    assert(data != NULL && bytes > 0);
    mpack_tree_init_data(&tree, data, bytes);
    mpack_tree_parse(&tree);
    assert(mpack_tree_error(&tree) == mpack_ok);
    root = mpack_tree_root(&tree);
    name = mpack_node_map_cstr(root, "name");
    assert(mpack_node_strlen(name) == 3);
    assert(memcmp(mpack_node_str(name), "Ada", 3) == 0);
    assert(mpack_node_u32(mpack_node_map_cstr(root, "retries")) == 4);
    assert(mpack_tree_destroy(&tree) == mpack_ok);
    free(data);
    puts("record: Ada, retries: 4");
    return 0;
}
