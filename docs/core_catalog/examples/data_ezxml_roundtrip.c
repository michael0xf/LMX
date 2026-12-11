#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "ezxml.h"
int main(void)
{
    const char *expected = "<note id=\"7\"><title>A &amp; B</title></note>";
    ezxml_t root = ezxml_new("note"), title, restored;
    char *encoded, *again;
    assert(root != NULL);
    assert(ezxml_set_attr(root, "id", "7") == root);
    title = ezxml_add_child(root, "title", 0);
    assert(title != NULL);
    assert(ezxml_set_txt(title, "A & B") == title);
    encoded = ezxml_toxml(root);
    assert(encoded != NULL && strcmp(encoded, expected) == 0);
    restored = ezxml_parse_str(encoded, strlen(encoded));
    assert(restored != NULL && ezxml_error(restored)[0] == '\0');
    assert(strcmp(ezxml_attr(restored, "id"), "7") == 0);
    again = ezxml_toxml(restored);
    assert(again != NULL && strcmp(again, expected) == 0);
    puts(again);
    free(again);
    ezxml_free(restored);
    free(encoded);
    ezxml_free(root);
    return 0;
}
