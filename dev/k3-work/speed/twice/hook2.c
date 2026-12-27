#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define N (1 << 18)
static void *fn[N], *by[N]; static unsigned long long n[N]; static int on;
static void say(void) { for (int i = 0; i < N; i++) if (fn[i] && n[i] > 20000) fprintf(stderr, "call %p %p %llu\n", fn[i], by[i], n[i]); }
void __cyg_profile_func_enter(void *f, void *from) __attribute__((no_instrument_function));
void __cyg_profile_func_exit(void *f, void *from) __attribute__((no_instrument_function));
void __cyg_profile_func_enter(void *f, void *from) {
    size_t h = ((((uintptr_t) f >> 4) * 2654435761U) ^ (((uintptr_t) from >> 2) * 40503U)) & (N - 1);
    if (!on) { on = 1; atexit(say); }
    while (fn[h] && (fn[h] != f || by[h] != from)) h = (h + 1) & (N - 1);
    fn[h] = f; by[h] = from; n[h]++;
}
void __cyg_profile_func_exit(void *f, void *from) { }
