/* MinGW's winpthreads may call either the import slot or the stdcall entry.
   Resolve the 64-bit clock at run time to keep the binary loadable on NT4. */
#include <windows.h>

typedef ULONGLONG (WINAPI *tick_fn)(void);
ULONGLONG WINAPI lmx_ticks(void) __asm__("_GetTickCount64@0");
ULONGLONG WINAPI lmx_ticks(void) {
    tick_fn native = (tick_fn)GetProcAddress(GetModuleHandleA("kernel32.dll"), "GetTickCount64");
    if (native) return native();

    /* Extend the 32-bit uptime across rollovers. Read the clock inside
       the retry loop to avoid miscounting a stale concurrent sample. */
    static volatile ULONGLONG last __attribute__((aligned(8)));
    for (;;) {
        ULONGLONG previous = __sync_val_compare_and_swap(&last, 0, 0);
        DWORD current = GetTickCount();
        ULONGLONG value = previous + (DWORD)(current - (DWORD)previous);
        if (__sync_bool_compare_and_swap(&last, previous, value)) return value;
    }
}
tick_fn lmx_tick_import __asm__("__imp__GetTickCount64@0") = lmx_ticks;
