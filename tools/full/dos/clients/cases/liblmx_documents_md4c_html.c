#include "common.h"
#include "md4c/src/md4c-html.h"
static void emit(const MD_CHAR *s, MD_SIZE n, void *arg) { fwrite(s, 1, n, stdout); }

int main(void)
{
    CHECK(md_html("# hello", 7, emit, 0, 0, 0) == 0);
    return 0;
}
