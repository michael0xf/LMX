#include <stdint.h>
#include <stdlib.h>
#define SLJIT_CONFIG_RISCV_32 1
#define SLJIT_EXECUTABLE_ALLOCATOR 0
#define SLJIT_MALLOC_EXEC(n,d) malloc(n)
#define SLJIT_FREE_EXEC(p,d) free(p)
#define SLJIT_CACHE_FLUSH(x,y) ((void)0)
#define SLJIT_DEBUG 0
#define SLJIT_VERBOSE 0
#define SLJIT_SINGLE_THREADED 1
#define SLJIT_UTIL_STACK 0
