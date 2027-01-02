#include "common.h"
#include "md4c/src/md4c.h"

static int block(MD_BLOCKTYPE type, void *detail, void *arg) { return 0; }
static int span(MD_SPANTYPE type, void *detail, void *arg) { return 0; }
static int text(MD_TEXTTYPE type, const MD_CHAR *s, MD_SIZE n, void *arg)
{
    fwrite(s, 1, n, stdout);
    return 0;
}

int main(void)
{
    MD_PARSER p = {.enter_block = block,
                   .leave_block = block,
                   .enter_span = span,
                   .leave_span = span,
                   .text = text};
    CHECK(md_parse("**hello**", 9, &p, 0) == 0);
    return 0;
}
