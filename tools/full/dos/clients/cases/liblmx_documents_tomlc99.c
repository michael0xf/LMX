#include "common.h"
#include "tomlc99/toml.h"

int main(void)
{
    int64_t n;
    CHECK(toml_utf8_to_ucs("я", 2, &n) == 2);
    printf("%04x", (unsigned)n);
    return 0;
}
