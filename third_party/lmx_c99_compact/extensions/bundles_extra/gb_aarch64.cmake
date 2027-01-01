# Adapt the hash-checked generated header only. Keep the vendor tree intact.
configure_file("${CMAKE_CURRENT_LIST_DIR}/src/gb_aarch64.h" "${_gen}/gb_aarch64.h" COPYONLY)
string(REPLACE "defined(__64BIT__)" "defined(__64BIT__) || defined(__aarch64__)" text "${text}")
string(REPLACE "#elif defined(__arm__)" "#elif defined(__arm__) || defined(__aarch64__)" text "${text}")
string(REPLACE "#else\n#error TODO(bill): Implement Atomics for this CPU"
  [=[#elif defined(__aarch64__)
#include "gb_aarch64.h"
#else
#error TODO(bill): Implement Atomics for this CPU]=] text "${text}")
# Spin lock acquisition must change an unlocked word from zero to one.
string(REPLACE "_compare_exchange(a, 1, 0)" "_compare_exchange(a, 0, 1)" text "${text}")
foreach(op yield_thread mfence sfence lfence)
  if(op STREQUAL "yield_thread")
    set(body [=[__asm__ __volatile__("yield" ::: "memory");]=])
  else()
    set(body "__atomic_thread_fence(__ATOMIC_SEQ_CST);")
  endif()
  string(REPLACE "gb_inline void gb_${op}(void) {\n#if defined(GB_SYSTEM_WINDOWS)"
    "gb_inline void gb_${op}(void) {\n#if defined(__aarch64__)\n    ${body}\n#elif defined(GB_SYSTEM_WINDOWS)"
    text "${text}")
endforeach()
string(REPLACE "#include <sys/sendfile.h>" "#include <sys/sendfile.h>\n#include <sys/syscall.h>" text "${text}")
string(REPLACE "#elif defined(GB_ARCH_32_BIT) && defined(GB_CPU_X86)"
  [=[#elif defined(GB_SYSTEM_LINUX) && defined(__aarch64__)
    thread_id = (u32)syscall(SYS_gettid);
#elif defined(GB_ARCH_32_BIT) && defined(GB_CPU_X86)]=] text "${text}")
string(REPLACE "#elif defined(__powerpc__)\n\tgb_inline u64 gb_rdtsc(void)"
  [=[#elif defined(__aarch64__)
    gb_inline u64 gb_rdtsc(void) {
        struct timespec ts;
        if (clock_gettime(CLOCK_MONOTONIC, &ts)) return 0;
        return (u64)ts.tv_sec * 1000000000u + (u64)ts.tv_nsec;
    }
#elif defined(__powerpc__)
    gb_inline u64 gb_rdtsc(void)]=] text "${text}")
# The non-x86 byte-copy fallback corrupts unaligned string appends on AArch64.
string(REPLACE [=[gb_inline void *gb_memcopy(void *dest, void const *source, isize n) {
#if defined(_MSC_VER)]=]
  [=[gb_inline void *gb_memcopy(void *dest, void const *source, isize n) {
#if defined(__aarch64__)
    if (dest && n > 0) __builtin_memcpy(dest, source, (size_t)n);
#elif defined(_MSC_VER)]=] text "${text}")
# AArch64 Linux char is unsigned. getc must preserve EOF or affinity probing
# hangs at the end of /proc/cpuinfo when the cpu-cores field is absent.
string(REPLACE "char c;\n\n#define AF__CHECK" "int c;\n\n#define AF__CHECK" text "${text}")
