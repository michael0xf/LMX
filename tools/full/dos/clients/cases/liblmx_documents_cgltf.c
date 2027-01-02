#include "common.h"
#include "cgltf/cgltf.h"

int main(void)
{
    char x[] = "a%20b";
    CHECK(cgltf_decode_uri(x) == 3);
    printf("%s", x);
    return 0;
}
