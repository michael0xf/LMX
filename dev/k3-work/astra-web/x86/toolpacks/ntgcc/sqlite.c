#include <stdio.h>
#include <string.h>
typedef struct sqlite3 sqlite3;
extern int sqlite3_open(const char *, sqlite3 **);
extern int sqlite3_exec(sqlite3 *, const char *, int (*)(void *,int,char **,char **), void *, char **);
extern int sqlite3_close(sqlite3 *);
static int result(void *out, int n, char **v, char **names) {
    if (n != 1 || !v[0] || strcmp(v[0], "42")) return 1;
    ++*(int *)out;
    return 0;
}
int main(void) {
    sqlite3 *db = NULL;
    int count = 0;
    if (sqlite3_open(":memory:", &db)) return 1;
    int rc = sqlite3_exec(db, "create table t(n); insert into t values(6),(7);"
        "select a.n*b.n from t a join t b on a.n<b.n",result,&count,NULL);
    if (sqlite3_close(db) || rc || count != 1) return 2;
    puts("SQLite OK");
    return 0;
}
