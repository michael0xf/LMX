#ifndef LMX_SERVER_CLIENTS_H
#define LMX_SERVER_CLIENTS_H
/* This is the entire ABI seen by generated LMX programs. No system DB
 * headers, compiler-specific database structures or C macros cross it. */
const char *lmx_mysql_version(void);
const char *lmx_postgresql_version(void);
const char *lmx_mongodb_version(void);
void *lmx_mysql_open(const char *, int, const char *, const char *, const char *, const char *);
void *lmx_postgresql_open(const char *);
void *lmx_mongodb_open(const char *);
int lmx_db_ready(void *);
int lmx_db_query(void *, const char *);
int lmx_db_find(void *, const char *, const char *, const char *, int);
int lmx_db_next(void *);
int lmx_db_columns(void *);
int lmx_db_null(void *, int);
const char *lmx_db_name(void *, int);
const char *lmx_db_text(void *, int);
const char *lmx_db_error(void *);
void lmx_db_close(void *);
#endif
