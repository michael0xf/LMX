#ifndef LMX_CUTE_SYNC_PROTOTYPES_H
#define LMX_CUTE_SYNC_PROTOTYPES_H

#include <cute_sync.h>

/* C99 declarations with () leave the arguments unspecified. All three
 * implementations in cute_sync.h (SDL, Windows, POSIX) define these
 * functions with no arguments, so supply the compatible prototypes. */
extern int cute_cacheline_size(void);
extern int cute_core_count(void);
extern int cute_ram_size(void);

#endif
