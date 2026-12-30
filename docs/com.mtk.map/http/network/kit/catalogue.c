/* Build-host tool, linked with the same SQLite as Commander. The public
   catalogue already checked the source hashes and removed private rows.
   Add only method numbers and identifier paths from the compiler's Q/T
   records. The input to this program is a disposable copy, never the MCP
   catalogue. See kernel/catalogue.lm2 for the line format. */
#include <sqlite3.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <errno.h>

static int letter(char c) {
    return c == '_' || (c >= 'A' && c <= 'Z') || (c >= 'a' && c <= 'z');
}

static int method_path(const char *s) {
    for (;;) {
        if (!letter(*s)) return 0;
        do ++s; while (letter(*s) || (*s >= '0' && *s <= '9'));
        if (!*s) return 1;
        if (*s++ != '\\') return 0;
    }
}

static int add_calls(FILE *rows, sqlite3_stmt *method, sqlite3_stmt *call) {
    char line[4096];
    while (fgets(line, sizeof line, rows)) {
        char *end = strchr(line, '\n');
        if (line[0] != 'Q' && line[0] != 'T') {
            /* A discarded N record may contain a very long literal. */
            if (!end) {
                int c;
                do c = fgetc(rows); while (c != '\n' && c != EOF);
            }
            continue;
        }
        if (!end || line[1] != '\t' || line[2] < '1' || line[2] > '9') return 0;
        *end = 0;
        if (end > line && end[-1] == '\r') end[-1] = 0;
        char *tab;
        errno = 0;
        long number = strtol(line + 2, &tab, 10);
        if (errno || *tab != '\t' || !method_path(tab + 1)) return 0;
        sqlite3_stmt *stmt = line[0] == 'Q' ? method : call;
        if (sqlite3_bind_int64(stmt, 1, number) != SQLITE_OK ||
            sqlite3_bind_text(stmt, 2, tab + 1, -1, SQLITE_TRANSIENT) != SQLITE_OK ||
            sqlite3_step(stmt) != SQLITE_DONE || sqlite3_reset(stmt) != SQLITE_OK)
            return 0;
    }
    return !ferror(rows);
}

static int check(sqlite3 *db, const char *sql) {
    sqlite3_stmt *stmt = NULL;
    int ok = sqlite3_prepare_v2(db, sql, -1, &stmt, NULL) == SQLITE_OK &&
             sqlite3_step(stmt) == SQLITE_ROW && sqlite3_column_int(stmt, 0) == 1;
    sqlite3_finalize(stmt);
    return ok;
}

int main(int argc, char **argv) {
    sqlite3 *db = NULL;
    sqlite3_stmt *method = NULL, *call = NULL;
    if (argc != 2) return 2;
    int ok = sqlite3_open_v2(argv[1], &db, SQLITE_OPEN_READWRITE, NULL) == SQLITE_OK &&
        sqlite3_exec(db, "PRAGMA trusted_schema=OFF; BEGIN", NULL, NULL, NULL) == SQLITE_OK &&
        check(db, "SELECT user_version=6 AND NOT EXISTS(SELECT 1 FROM kernel_call) "
                  "AND NOT EXISTS(SELECT 1 FROM sqlite_schema WHERE name='source_line') "
                  "FROM pragma_user_version") &&
        /* Keep public method paths (including their package spelling).
           A call made by the kernel itself can have an unpublished caller. */
        sqlite3_prepare_v2(db, "INSERT INTO method(number,path) VALUES(?1,?2) "
                              "ON CONFLICT(number) DO NOTHING", -1, &method, NULL) == SQLITE_OK &&
        sqlite3_prepare_v2(db, "INSERT INTO kernel_call(caller,path) VALUES(?1,?2)",
                           -1, &call, NULL) == SQLITE_OK &&
        add_calls(stdin, method, call) &&
        check(db, "SELECT EXISTS(SELECT 1 FROM kernel_call) AND NOT EXISTS("
                  "SELECT 1 FROM kernel_call k LEFT JOIN method m ON m.number=k.caller "
                  "WHERE m.number IS NULL)") &&
        /* LMXD at bytes 68..71 lets a repack distinguish this generated
           image from an unrelated SQLite database with the same name. */
        sqlite3_exec(db, "PRAGMA application_id=0x4c4d5844; COMMIT", NULL, NULL, NULL) == SQLITE_OK;
    if (!ok) {
        if (sqlite3_errcode(db) == SQLITE_OK) fputs("Invalid Commander catalogue or kernel rows\n", stderr);
        else fprintf(stderr, "Commander catalogue: %s\n", sqlite3_errmsg(db));
    }
    sqlite3_finalize(call);
    sqlite3_finalize(method);
    if (sqlite3_close(db) != SQLITE_OK) ok = 0;
    return ok ? 0 : 1;
}
