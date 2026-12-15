#include <assert.h>
#include <stdio.h>
#include "utf8.h"
int main(void)
{
    const char *input = "Привет, LMX!";
    size_t characters, bytes;
    assert(utf8valid(input) == NULL);
    characters = utf8len(input);
    bytes = utf8size_lazy(input);
    assert(characters == 12 && bytes == 18);
    printf("code points: %zu, bytes: %zu\n", characters, bytes);
    return 0;
}
