#include "common.h"
#include "extensions/embeddings/include/lmx_static_embeddings.h"

int main(void)
{
    float x[] = {1, 10, 3, 20};
    lmx_embedding_table table = {x, 4, 2, 2};
    uint32_t ids[] = {0, 1};
    float out[2];
    CHECK(!lmx_static_embeddings_encode_ids(&table, ids, 2, 0, out, 2));
    printf("%.0f %.0f", out[0], out[1]);
    return 0;
}
