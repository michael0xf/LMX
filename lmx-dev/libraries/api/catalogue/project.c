/* Host-only projection for AgentIndex.selection. Never ship the input tree,
   source lines, bindings, timestamps, or a filesystem path in this image. */
#include <stdio.h>
#include <sqlite3.h>

static int project(sqlite3 *db)
{
    static const char sql[] =
        "PRAGMA temp_store=MEMORY;"
        "ATTACH ':memory:' AS image;"
        "PRAGMA image.page_size=1024;"
        "CREATE TABLE image.method(number INTEGER PRIMARY KEY,path TEXT NOT NULL);"
        "CREATE TABLE image.signature(method INTEGER NOT NULL,idx INTEGER NOT NULL,"
        " name TEXT NOT NULL,type TEXT NOT NULL,PRIMARY KEY(method,idx)) WITHOUT ROWID;"
        "INSERT INTO image.method SELECT number,path FROM main.method ORDER BY number;"
        "INSERT INTO image.signature SELECT method,idx,name,type FROM main.signature"
        " ORDER BY method,idx;";
    unsigned char *image;
    sqlite3_int64 size = 0, i;
    if (sqlite3_exec(db, sql, NULL, NULL, NULL) != SQLITE_OK)
        return 1;
    image = sqlite3_serialize(db, "image", &size, 0);
    if (!image || size <= 0) {
        sqlite3_free(image);
        return 1;
    }
    puts("static const unsigned char li_catalogue_image[] = {");
    for (i = 0; i < size; ++i)
        printf("%u,%s", (unsigned)image[i], i % 24 == 23 ? "\n" : "");
    puts("\n};");
    sqlite3_free(image);
    return fflush(stdout) != 0 || ferror(stdout);
}

int main(int argc, char **argv)
{
    sqlite3 *db = NULL;
    int failed;
    if (argc != 2) return 2;
    /* ATTACH inherits access flags from main. Only image is written, and
       omitting CREATE keeps a missing build from becoming an empty database. */
    failed = sqlite3_open_v2(argv[1], &db, SQLITE_OPEN_READWRITE, NULL) != SQLITE_OK
          || project(db);
    if (failed) fprintf(stderr, "MCP catalogue projection failed: %s\n", sqlite3_errmsg(db));
    return sqlite3_close(db) != SQLITE_OK || failed;
}
