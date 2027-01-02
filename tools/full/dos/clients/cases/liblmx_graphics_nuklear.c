#include "common.h"
#include "nuklear/nuklear.h"

int main(void)
{
    struct nk_color c = nk_rgba(1, 2, 3, 4);
    hex(&c, 4);
    return 0;
}
