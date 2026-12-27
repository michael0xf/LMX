/* An ordinary C99 caller. All checks run in the embedded LMX program. */
#include "lmx_loader.h"

int main(void)
{
    return lmx_loader_check();
}
