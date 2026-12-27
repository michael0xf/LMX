#ifndef LMX_DB_BROWSE_H
#define LMX_DB_BROWSE_H
#include <sqlite3.h>
#include <stddef.h>

/* A row owns its names and the exact values the user saw. Buffers for
 * TEXT and BLOB are length-delimited. NULL is a separate storage class. */
enum { LMX_NATIVE = 0, LMX_DISPLAY, LMX_OID_HEX };
typedef struct {
    int type;
    sqlite3_int64 integer;
    double real;
    void *data;
    int bytes;
    int representation; /* Ordinary, display-only, or explicit ObjectId hex. */
} LmxCell;

typedef struct {
    int column;
    LmxCell value;
} LmxEdit;

typedef struct {
    int cols;
    char **names;
    LmxCell *cells;
    int display_only; /* Includes a representation that cannot be round-tripped. */
    void *bson; /* Owned raw BSON for a MongoDB document, otherwise NULL. */
    int bson_bytes;
    int cell_insert; /* Only selected fields, insert only, no aliases or overwrite. */
    /* Explicit destination marks. Each row is checked and written once. */
    LmxEdit *edits;
    int edit_count;
} LmxRow;

static inline const LmxCell *lmx_row_edit(const LmxRow *r, int col)
{
    for (int i = 0; i < r->edit_count; i++)
        if (r->edits[i].column == col) return &r->edits[i].value;
    return NULL;
}
#endif
