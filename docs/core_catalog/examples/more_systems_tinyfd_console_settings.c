#include <assert.h>
#include <stdio.h>
#include "tinyfiledialogs.h"

int main(void) {
    int original = tinyfd_getGlobalInt("tinyfd_forceConsole");
    assert(original >= 0);
    assert(tinyfd_setGlobalInt("tinyfd_forceConsole", 1) == 1);
    assert(tinyfd_getGlobalInt("tinyfd_forceConsole") == 1);
    assert(tinyfd_setGlobalInt("unknown_setting", 1) == -1);
    assert(tinyfd_setGlobalInt("tinyfd_forceConsole", original) == original);
    assert(tinyfd_getGlobalInt("tinyfd_forceConsole") == original);
    puts("dialog console preference set and restored");
    return 0;
}
