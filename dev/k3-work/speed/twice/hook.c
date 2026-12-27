/* calls by function: gcc -finstrument-functions on the tool, this file without it; at exit `call ADDRESS COUNT` lines */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static void *fn[1 << 15]; static unsigned long long n[1 << 15]; static int on;
static void say(void) { for (int i = 0; i < 1 << 15; i++) if (fn[i]) fprintf(stderr, "call %p %llu\n", fn[i], n[i]); }
void __cyg_profile_func_enter(void *f, void *from) __attribute__((no_instrument_function));
void __cyg_profile_func_exit(void *f, void *from) __attribute__((no_instrument_function));
void __cyg_profile_func_enter(void *f, void *from) {
    size_t h = (((uintptr_t) f >> 4) * 2654435761U) & ((1 << 15) - 1);
    if (!on) { on = 1; atexit(say); }
    while (fn[h] && fn[h] != f) h = (h + 1) & ((1 << 15) - 1);
    fn[h] = f; n[h]++;
}
void __cyg_profile_func_exit(void *f, void *from) { }
