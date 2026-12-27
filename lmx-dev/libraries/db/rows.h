#ifndef LMX_DB_ROWS_H
#define LMX_DB_ROWS_H
#include "browse.h"

/* The panel owns the connection and the immutable row and cell snapshots
 * until free. No transaction, cursor or write lock survives either call.
 * Copy accepts a field subset. Edit and delete require the full original row. */
typedef struct LmxPlan LmxPlan;
enum { LMX_ROWS_COPY = 1, LMX_ROWS_DELETE = 2, LMX_ROWS_EDIT = 3 };

/* 0 refused, 1 ready, 2 requires explicit approval to overwrite. */
int lmx_rows_prepare(sqlite3 *db, const char *table, int action,
                     const LmxRow *rows, int count, int column,
                     const LmxCell *value, LmxPlan **out, char *error, int capacity);
/* One value for each target row in visible order. */
int lmx_rows_edit(sqlite3 *db, const char *table, const LmxRow *rows, int count,
                  int column, const LmxCell *values, LmxPlan **out, char *error, int capacity);
int lmx_rows_conflicts(const LmxPlan *plan);
/* A display string borrowed from the plan. Empty for zero or several keys. */
const char *lmx_rows_conflict_key(const LmxPlan *plan);
/* Single-use, atomic. Returns 1 on commit and 0 on failure. */
int lmx_rows_apply(LmxPlan *plan, char *error, int capacity);
int lmx_rows_move(LmxPlan *dest, LmxPlan *source, int same_file, char *error, int capacity);
void lmx_rows_free(LmxPlan *plan);
#endif
