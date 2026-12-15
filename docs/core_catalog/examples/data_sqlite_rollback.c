#include <assert.h>
#include <stdio.h>
#include "sqlite3.h"
int main(void)
{
    sqlite3 *connection = NULL;
    sqlite3_stmt *query = NULL;
    int balance;
    assert(sqlite3_open(":memory:", &connection) == SQLITE_OK);
    assert(sqlite3_exec(connection, "CREATE TABLE account(balance INT); INSERT INTO account VALUES(50)", NULL, NULL, NULL) == SQLITE_OK);
    assert(sqlite3_exec(connection, "BEGIN; UPDATE account SET balance=balance-20", NULL, NULL, NULL) == SQLITE_OK);
    assert(sqlite3_get_autocommit(connection) == 0);
    assert(sqlite3_exec(connection, "ROLLBACK", NULL, NULL, NULL) == SQLITE_OK);
    assert(sqlite3_get_autocommit(connection) != 0);
    assert(sqlite3_prepare_v2(connection, "SELECT balance FROM account", -1, &query, NULL) == SQLITE_OK);
    assert(sqlite3_step(query) == SQLITE_ROW);
    balance = sqlite3_column_int(query, 0);
    assert(balance == 50);
    assert(sqlite3_step(query) == SQLITE_DONE);
    assert(sqlite3_finalize(query) == SQLITE_OK);
    assert(sqlite3_close(connection) == SQLITE_OK);
    printf("balance after rollback: %d\n", balance);
    return 0;
}
