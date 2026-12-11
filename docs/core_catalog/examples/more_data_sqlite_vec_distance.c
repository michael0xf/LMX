#include <assert.h>
#include <stdio.h>
#include <sqlite3.h>
#include "sqlite-vec.h"

int main(void)
{
    sqlite3 *database = NULL;
    sqlite3_stmt *query = NULL;
    assert(sqlite3_open(":memory:", &database) == SQLITE_OK);
    assert(sqlite3_vec_init(database, NULL, NULL) == SQLITE_OK);
    assert(sqlite3_prepare_v2(database, "SELECT vec_distance_L2('[1,2]', '[4,6]')", -1, &query, NULL) == SQLITE_OK);
    assert(sqlite3_step(query) == SQLITE_ROW && sqlite3_column_double(query, 0) == 5.0);
    assert(sqlite3_step(query) == SQLITE_DONE);
    assert(sqlite3_finalize(query) == SQLITE_OK && sqlite3_close(database) == SQLITE_OK);
    puts("SQLite vector L2 distance: 5");
    return 0;
}
