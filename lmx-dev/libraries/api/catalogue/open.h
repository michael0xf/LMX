/* Appended to the image by embed.sh, included after the bundled SQLite.
   One private connection per owner. SQLite borrows this immutable image
   until sqlite3_close, without taking ownership or consulting any files. */
static sqlite3 *li_catalogue_open(void)
{
    sqlite3 *db = NULL;
    sqlite3_int64 bytes = (sqlite3_int64)sizeof li_catalogue_image;
    if (sqlite3_open_v2(":memory:", &db, SQLITE_OPEN_READWRITE | SQLITE_OPEN_CREATE |
                        SQLITE_OPEN_MEMORY | SQLITE_OPEN_PRIVATECACHE, NULL) != SQLITE_OK ||
        sqlite3_deserialize(db, "main", (unsigned char *)li_catalogue_image,
                            bytes, bytes, SQLITE_DESERIALIZE_READONLY) != SQLITE_OK ||
        sqlite3_exec(db, "PRAGMA temp_store=MEMORY; PRAGMA query_only=ON;",
                     NULL, NULL, NULL) != SQLITE_OK) {
        sqlite3_close(db);
        return NULL;
    }
    return db;
}
