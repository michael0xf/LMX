#include <assert.h>
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include "more_data_flashdb_types.h"

int main(void)
{
    more_data_kv_database database = {0};
    struct fdb_default_kv defaults = {NULL, 0};
    uint32_t sector_size = 4096, maximum_size = 16384;
    bool file_mode = true;
    const char *value;
    char path[32];
    int i;
    fdb_kvdb_control(&database, FDB_KVDB_CTRL_SET_SEC_SIZE, &sector_size);
    fdb_kvdb_control(&database, FDB_KVDB_CTRL_SET_MAX_SIZE, &maximum_size);
    fdb_kvdb_control(&database, FDB_KVDB_CTRL_SET_FILE_MODE, &file_mode);
    assert(fdb_kvdb_init(&database, "example", ".", &defaults, NULL) == FDB_NO_ERR);
    assert(fdb_kv_set(&database, "mode", "auto") == FDB_NO_ERR);
    assert(fdb_kvdb_deinit(&database) == FDB_NO_ERR);
    memset(&database, 0, sizeof database);
    fdb_kvdb_control(&database, FDB_KVDB_CTRL_SET_SEC_SIZE, &sector_size);
    fdb_kvdb_control(&database, FDB_KVDB_CTRL_SET_MAX_SIZE, &maximum_size);
    fdb_kvdb_control(&database, FDB_KVDB_CTRL_SET_FILE_MODE, &file_mode);
    assert(fdb_kvdb_init(&database, "example", ".", &defaults, NULL) == FDB_NO_ERR);
    value = fdb_kv_get(&database, "mode");
    assert(value != NULL && strcmp(value, "auto") == 0);
    assert(fdb_kvdb_check(&database) == FDB_NO_ERR && fdb_kvdb_deinit(&database) == FDB_NO_ERR);
    for (i = 0; i < 4; ++i) { assert(snprintf(path, sizeof path, "example.fdb.%d", i) > 0); remove(path); }
    puts("FlashDB after reopen: mode=auto");
    return 0;
}
