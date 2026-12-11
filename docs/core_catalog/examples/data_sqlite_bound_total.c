#include <assert.h>
#include <stdio.h>
#include "sqlite3.h"
int main(void)
{
    sqlite3 *connection = NULL;
    sqlite3_stmt *statement = NULL;
    int total;
    assert(sqlite3_open(":memory:", &connection) == SQLITE_OK);
    assert(sqlite3_exec(connection, "CREATE TABLE item(quantity INT, price INT)", NULL, NULL, NULL) == SQLITE_OK);
    assert(sqlite3_prepare_v2(connection, "INSERT INTO item VALUES(?1, ?2)", -1, &statement, NULL) == SQLITE_OK);
    assert(sqlite3_bind_int(statement, 1, 3) == SQLITE_OK);
    assert(sqlite3_bind_int(statement, 2, 8) == SQLITE_OK);
    assert(sqlite3_step(statement) == SQLITE_DONE);
    assert(sqlite3_reset(statement) == SQLITE_OK);
    assert(sqlite3_bind_int(statement, 1, 2) == SQLITE_OK);
    assert(sqlite3_bind_int(statement, 2, 9) == SQLITE_OK);
    assert(sqlite3_step(statement) == SQLITE_DONE);
    assert(sqlite3_finalize(statement) == SQLITE_OK);
    statement = NULL;
    assert(sqlite3_prepare_v2(connection, "SELECT sum(quantity * price) FROM item", -1, &statement, NULL) == SQLITE_OK);
    assert(sqlite3_step(statement) == SQLITE_ROW);
    total = sqlite3_column_int(statement, 0);
    assert(total == 42);
    assert(sqlite3_step(statement) == SQLITE_DONE);
    assert(sqlite3_finalize(statement) == SQLITE_OK);
    assert(sqlite3_close(connection) == SQLITE_OK);
    printf("invoice total: %d\n", total);
    return 0;
}
