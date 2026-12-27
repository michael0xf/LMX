#ifndef LMX_REMOTE_H
#define LMX_REMOTE_H
#include "../browse.h"

/* A handle and its result cursor belong to one panel. Connection URLs are
 * borrowed only for open. Diagnostics do not include server-supplied text. */
typedef struct LmxRemote LmxRemote;

LmxRemote *lmx_remote_open(const char *url, char *error, int capacity);
void lmx_remote_close(LmxRemote *r);
/* Driver-parsed host[:port] and default database only. Never a raw URL. */
void lmx_remote_label(LmxRemote *r, char *out, int capacity);
int lmx_remote_table(LmxRemote *r, int depth);
/* Caller frees the array of primary-key ordinals in SQL column order.
 * NULL when the complete key is unknown, hidden or absent. */
int *lmx_remote_keys(LmxRemote *r, const LmxRow *first);
/* On success the caller owns every returned name, TEXT/BLOB buffer, cell
 * and row array. Lists are a single TEXT column with the object name. */
int lmx_remote_read(LmxRemote *r, int depth, const char **path, int offset, int limit,
                    const char *filter_column, const char *filter_op, const LmxCell *filter_value,
                    const char *sort, int descending, LmxRow **out, int *count, char *error, int capacity);
/* Only for the explicitly confirmed editor command. Never replay on refresh. */
int lmx_remote_command(LmxRemote *r, const char *text, int limit, LmxRow **out,
                       int *count, char *error, int capacity);
typedef struct LmxRemotePlan LmxRemotePlan;
/* The caller holds the selected rows and connection until plan disposal. */
int lmx_remote_stage(LmxRemote *r, const char **path, int action,
                     const LmxRow *rows, int count, int column, const LmxCell *value,
                     LmxRemotePlan **out, char *error, int capacity);
int lmx_remote_edit(LmxRemote *r, const char **path, const LmxRow *rows, int count,
                    const int *columns, const LmxCell *values, LmxRemotePlan **out,
                    char *error, int capacity);
int lmx_remote_same_collection(const LmxRemotePlan *a, const LmxRemotePlan *b);
int lmx_remote_recheck(LmxRemotePlan *p, char *error, int capacity);
int lmx_remote_commit(LmxRemotePlan *p, char *error, int capacity);
int lmx_remote_conflicts(const LmxRemotePlan *p);
const char *lmx_remote_key(const LmxRemotePlan *p);
int lmx_remote_aliased(const LmxRemotePlan *p);
void lmx_remote_discard(LmxRemotePlan *p);
#endif
