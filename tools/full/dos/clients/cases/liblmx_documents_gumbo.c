#include "common.h"
#include "gumbo/src/gumbo.h"

int main(void)
{
    printf("%s", gumbo_normalized_tagname(gumbo_tag_enum("DIV")));
    return 0;
}
