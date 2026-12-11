#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "cgltf.h"

int main(void)
{
    const char json[] = "{\"asset\":{\"version\":\"2.0\"},\"nodes\":[{\"translation\":[2,3,4]}],\"scenes\":[{\"nodes\":[0]}],\"scene\":0}";
    cgltf_options options = {0};
    cgltf_data *data = NULL;
    cgltf_float matrix[16];
    assert(cgltf_parse(&options, json, strlen(json), &data) == cgltf_result_success);
    assert(cgltf_validate(data) == cgltf_result_success && data->nodes_count == 1);
    cgltf_node_transform_world(&data->nodes[0], matrix);
    assert(matrix[0] == 1 && matrix[5] == 1 && matrix[10] == 1 && matrix[15] == 1);
    assert(matrix[12] == 2 && matrix[13] == 3 && matrix[14] == 4);
    cgltf_free(data);
    puts("world translation: 2, 3, 4");
    return 0;
}
