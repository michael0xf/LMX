#include "common.h"
#include "microtar/src/microtar.h"

int main(void)
{
    mtar_t t;
    CHECK(!mtar_open(&t, "one.tar", "w"));
    CHECK(!mtar_write_file_header(&t, "hello", 3));
    CHECK(!mtar_write_data(&t, "LMX", 3));
    CHECK(!mtar_finalize(&t));
    CHECK(!mtar_close(&t));
    FILE *f = fopen("one.tar", "rb");
    char s[3];
    CHECK(f && !fseek(f, 512, SEEK_SET) && fread(s, 1, 3, f) == 3);
    fwrite(s, 1, 3, stdout);
    fclose(f);
    return 0;
}
