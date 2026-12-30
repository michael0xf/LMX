#ifndef LMX_X86_ABI_H
#define LMX_X86_ABI_H

/* The product's C compiler decides the ABI, including the clock's native
   representation. A 64-bit host can produce a 32-bit program and graph. */
#include <limits.h>
#include <stddef.h>
#include <stdint.h>
#include <time.h>
#if !defined(__i386__) && !defined(_M_IX86)
#error "Select a 32-bit x86 compiler for this target"
#endif
#define LMX_ABI_ASSERT(name, expression) typedef char lmx_x86_##name[(expression) ? 1 : -1]
LMX_ABI_ASSERT(byte, CHAR_BIT == 8);
LMX_ABI_ASSERT(pointer, sizeof(void *) == 4 && sizeof(uintptr_t) == sizeof(void *));
LMX_ABI_ASSERT(size, sizeof(size_t) == sizeof(void *) && sizeof(ptrdiff_t) == sizeof(void *));
LMX_ABI_ASSERT(integer, sizeof(int) == 4 && sizeof(long) == 4 && sizeof(uint64_t) == 8);
LMX_ABI_ASSERT(extended, sizeof(long double) == 12);
#if defined(_WIN32) || defined(__DJGPP__)
LMX_ABI_ASSERT(wide, sizeof(wchar_t) == 2);
#else
LMX_ABI_ASSERT(wide, sizeof(wchar_t) == 4);
#endif
#undef LMX_ABI_ASSERT
#endif
