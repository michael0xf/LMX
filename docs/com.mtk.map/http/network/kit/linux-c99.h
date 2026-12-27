/* _GNU_SOURCE is needed for threads, PTYs and file operations. Starting
   with glibc 2.38 it also opts sscanf/strtoul into the C23 binary prefix
   rules even for -std=c99. Keep the pre-C23 declarations for this kit.
   Do not pre-load features.h in files that choose their own feature set. */
#ifdef _GNU_SOURCE
# include <features.h>
# ifdef __GLIBC_USE_C2X_STRTOL
#  undef __GLIBC_USE_C2X_STRTOL
#  define __GLIBC_USE_C2X_STRTOL 0
# endif
# ifdef __GLIBC_USE_C23_STRTOL
#  undef __GLIBC_USE_C23_STRTOL
#  define __GLIBC_USE_C23_STRTOL 0
# endif
#endif
