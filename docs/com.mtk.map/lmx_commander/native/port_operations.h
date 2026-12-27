/* Tool 216 writes c.stat as 'stat', which is the function, not the tag.
 * See L2-GAPS.md. All descriptor operations are in operations.lm2. */
#ifndef LMX_COMMANDER_PORT_OPERATIONS_H
#define LMX_COMMANDER_PORT_OPERATIONS_H
#include <sys/stat.h>
#include <stdio.h>
#if defined(__APPLE__)
/* The same nanosecond checks cover file transfer, text editing and ZIP. */
#ifndef st_ctim
#define st_ctim st_ctimespec
#endif
#ifndef st_mtim
#define st_mtim st_mtimespec
#endif
#endif
#include "../ports/rename_exclusive.h"
typedef struct stat CmdFsStat;
#endif
