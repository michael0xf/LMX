#include <stdio.h>
#include <stdlib.h>
unsigned long save_r11, steps;
static void __attribute__((destructor)) show_count(void) {
    if (!steps) abort();
    printf("NoMap.run %lu instructions\n", steps);
}
