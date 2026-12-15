#include <assert.h>
#include <stdio.h>
#include "sqlite3.h"
int main(void)
{
    sqlite3 *original = NULL, *snapshot = NULL;
    sqlite3_backup *backup;
    sqlite3_stmt *query = NULL;
    int saved;
    assert(sqlite3_open(":memory:", &original) == SQLITE_OK);
    assert(sqlite3_open(":memory:", &snapshot) == SQLITE_OK);
    assert(sqlite3_exec(original, "CREATE TABLE counter(value INT); INSERT INTO counter VALUES(7)", NULL, NULL, NULL) == SQLITE_OK);
    backup = sqlite3_backup_init(snapshot, "main", original, "main");
    assert(backup != NULL);
    assert(sqlite3_backup_step(backup, -1) == SQLITE_DONE);
    assert(sqlite3_backup_finish(backup) == SQLITE_OK);
    assert(sqlite3_exec(original, "UPDATE counter SET value=99", NULL, NULL, NULL) == SQLITE_OK);
    assert(sqlite3_prepare_v2(snapshot, "SELECT value FROM counter", -1, &query, NULL) == SQLITE_OK);
    assert(sqlite3_step(query) == SQLITE_ROW);
    saved = sqlite3_column_int(query, 0);
    assert(saved == 7);
    assert(sqlite3_finalize(query) == SQLITE_OK);
    assert(sqlite3_close(snapshot) == SQLITE_OK);
    assert(sqlite3_close(original) == SQLITE_OK);
    printf("snapshot value: %d\n", saved);
    return 0;
}
