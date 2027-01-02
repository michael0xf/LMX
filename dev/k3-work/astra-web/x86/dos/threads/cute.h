/* Include only when building cute_sync. DJGPP implements sysconf, but
   does not define the Linux page, cache and CPU queries used by cute. */
#ifndef LMX_DOS_CUTE_H
#define LMX_DOS_CUTE_H
#include <stdint.h>
#include <unistd.h>
#include <dpmi.h>
#include <limits.h>
#define _SC_NPROCESSORS_ONLN 100
#define _SC_LEVEL1_DCACHE_LINESIZE 101
#define _SC_PHYS_PAGES 102
#define _SC_PAGESIZE 103
static inline long lmx_cute_sysconf(int name)
{
    switch (name) {
    case _SC_NPROCESSORS_ONLN: return 1; /* single DOS virtual CPU */
    case _SC_LEVEL1_DCACHE_LINESIZE: return -1; /* not exposed by DPMI */
    case _SC_PAGESIZE: return getpagesize();
    case _SC_PHYS_PAGES: {
        __dpmi_free_mem_info info;
        if (__dpmi_get_free_memory_information(&info) ||
            info.total_number_of_physical_pages == ULONG_MAX) return -1;
        return info.total_number_of_physical_pages;
    }
    default: return sysconf(name);
    }
}
#define sysconf lmx_cute_sysconf
#endif
