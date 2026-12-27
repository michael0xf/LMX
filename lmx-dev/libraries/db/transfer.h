#ifndef LMX_TRANSFER_H
#define LMX_TRANSFER_H
#include "page.h"
#include "rows.h"

enum { LMX_ROWS_MOVE = 4, LMX_CELL_COPY = 5, LMX_CELL_MOVE = 6, LMX_CELLS_CLEAR = 7 };
typedef struct {
    LmxPlan *local;
#ifdef LMX_NAV_SERVERS
    LmxRemotePlan *remote;
#endif
} LmxChange;

/* No widget pointers cross the worker boundary. The caller pins the two
 * pages, their sessions and the edit buffer through the decision. */
typedef struct {
    LmxPage *from, *to;
    LmxChange destination, removal;
    LmxRow selected[PAGE_ROWS], mapped[PAGE_ROWS];
    LmxRow recipients[PAGE_ROWS], separate[PAGE_ROWS];
    LmxEdit *edits, *source_edits;
    int edit_count, source_count;
    int action, count, column, dest_column, targets;
    int src_columns[PAGE_ROWS], dst_columns[PAGE_ROWS];
    LmxCell value, values[PAGE_ROWS], empty[PAGE_ROWS];
    int same_file, conflicts, committed, result, apply;
    const char *key, *alias, *marked_column;
    int oid;
    char error[DB_MESSAGE];
} LmxTransfer;

int lmdb_same_key(const LmxRow *a, const LmxRow *b, const int *key);
void lmdb_transfer(void *job);
void lmdb_dispose_transfer(LmxTransfer *t);
#endif
