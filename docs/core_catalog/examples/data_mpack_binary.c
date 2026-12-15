#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "mpack.h"
int main(void)
{
    const char *payload = "A\0B!";
    mpack_writer_t writer;
    mpack_tree_t tree;
    mpack_node_t value;
    char *data = NULL;
    size_t bytes = 0;
    mpack_writer_init_growable(&writer, &data, &bytes);
    mpack_write_bin(&writer, payload, 4);
    assert(mpack_writer_destroy(&writer) == mpack_ok);
    mpack_tree_init_data(&tree, data, bytes);
    mpack_tree_parse(&tree);
    assert(mpack_tree_error(&tree) == mpack_ok);
    value = mpack_tree_root(&tree);
    assert(mpack_node_bin_size(value) == 4);
    assert(memcmp(mpack_node_bin_data(value), payload, 4) == 0);
    assert(mpack_tree_destroy(&tree) == mpack_ok);
    free(data);
    puts("binary bytes: 4, zero preserved");
    return 0;
}
