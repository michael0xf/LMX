#ifndef LMX_DB_BROWSE_H
#define LMX_DB_BROWSE_H
#include <sqlite3.h>

/* A row owns its names and the exact values the user saw. Buffers for
 * TEXT and BLOB are length-delimited. NULL is a separate storage class. */
typedef struct {
    int type;
    sqlite3_int64 integer;
    double real;
    void *data;
    int bytes;
} LmxCell;

typedef struct {
    int cols;
    char **names;
    LmxCell *cells;
    int display_only; /* Includes a representation that cannot be round-tripped. */
} LmxRow;
#endif
