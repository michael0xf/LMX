#ifndef LMX_REMOTE_WRITE_H
#define LMX_REMOTE_WRITE_H
#include "client_internal.h"
#include "../rows.h"
#include "remote.h"

/* Each call runs on the owner of the destination session. The source and
 * replacement are immutable for the lifetime of the plan. During review
 * record the schema and the complete previous contents (including absence)
 * for every target. During apply the same calls compare those snapshots. */
typedef struct {
    const char *path[2]; /* SQL schema/database, table. Mongo collection at [0]. */
    const LmxRow *rows;
    int count, action, column, apply;
    const LmxCell *value;
    char *error;
    int capacity;
    void *state;
} LmxWrite;

int lmx_write_column(const LmxWrite *w, int row);
const LmxCell *lmx_write_value(const LmxWrite *w, int row);
const LmxCell *lmx_write_replacement(const LmxWrite *w, int row, int col);
int lmx_write_read_sql(struct client *db, LmxRow *row);
void lmx_write_free_row(LmxRow *row);
struct client *lmx_write_client(LmxRemote *r);
int lmx_pg_write(struct client *db, LmxWrite *w);
int lmx_mysql_write(struct client *db, LmxWrite *w);
int lmx_mongo_write(struct client *db, LmxWrite *w);

/* All return 1 on success, 0 on refusal (error already set).
 * Use NULL,0 for absence (distinct from non-null empty bytes).
 * Call lmx_write_checked once before COMMIT, after the last snapshot. */
int lmx_write_snapshot(LmxWrite *w, const void *bytes, size_t length);
int lmx_write_conflict(LmxWrite *w, const char *description);
int lmx_write_checked(LmxWrite *w);
int lmx_write_error(LmxWrite *w, const char *reason);
/* SQL destination only. After discovering metadata, call once before
 * resolving column names. Target PK must be exactly the column id and
 * target must have no _id for the confirmed Mongo _id -> id mapping.
 * Re-read w->rows after the call. */
int lmx_write_sql_names(LmxWrite *w, int sole_id_key, int has_underscore_id);
#endif
