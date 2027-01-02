#include "common.h"
extern const char *gb_path_base_name(const char *);
extern const char *gb_path_extension(const char *);

int main(void)
{
    const char path[] = "/tmp/lmx.ini";
    printf("%s %s", gb_path_base_name(path), gb_path_extension(path));
    return 0;
}
