#include "common.h"
#include "sqlite3/sqlite3.h"

int main(void)
{
    sqlite3 *db = NULL;
    sqlite3_stmt *s;
    CHECK(!sqlite3_open(":memory:", &db));
    CHECK(!sqlite3_prepare_v2(db, "SELECT 6*7 AS value", -1, &s, NULL));
    CHECK(sqlite3_step(s) == SQLITE_ROW);
    printf("%d", sqlite3_column_int(s, 0));
    CHECK(!sqlite3_finalize(s));
    CHECK(!sqlite3_close(db));
    return 0;
}
