/* Static Linux ARM64 has its own loader catalogue platform. Fail before
   translating the applications if given the host compiler or a glibc SDK. */
#include <features.h>
#if !defined(__linux__) || !defined(__aarch64__) || !defined(__AARCH64EL__) || \
    defined(__GLIBC__) || defined(__BIONIC__) || defined(__UCLIBC__)
#error Select a little-endian AArch64 Linux musl compiler with ARM64_CC
#endif
#include "atomics.c"
