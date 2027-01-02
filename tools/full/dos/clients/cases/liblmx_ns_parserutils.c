#include "common.h"
#include "libparserutils/include/parserutils/charset/mibenum.h"

int main(void)
{
    printf("%d", parserutils_charset_mibenum_from_name("UTF-8", 5));
    return 0;
}
