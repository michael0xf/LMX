/* Tool 216 writes c.stat as 'stat', which is the function, not the tag.
 * See L2-GAPS.md. All descriptor operations are in operations.lm2. */
#ifndef LMX_COMMANDER_PORT_OPERATIONS_H
#define LMX_COMMANDER_PORT_OPERATIONS_H
#include <sys/stat.h>
typedef struct stat CmdFsStat;
#endif
