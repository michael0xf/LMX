/* Independent host for the SQLite scalar profile. Only the version macro
 * comes from sqlite3.h. The call itself goes through the module. */
#include "lmx_module.h"
#include "lmx.h"
#include "sqlite3.h"
#include <stdio.h>
#include <string.h>

int main(void)
{
    const lmx_module *m = lmx_module_v1();
    const lmx_entry *entry;
    long out = -1;
    if (!m || m->abi != LMX_MODULE_ABI || m->count != 1 || !m->entries) return 1;
    entry = &m->entries[0];
    if (entry->argc || !entry->call || !entry->id || !entry->name ||
        !entry->standard || strcmp(entry->id, "capi_606884d65faa1050") ||
        strcmp(entry->name, "db.sql.sqlite3\\libversion_number") ||
        strcmp(entry->standard, "db.sql\\libversion_number")) return 2;
    if (entry->call(NULL, NULL) != LMX_ARGUMENT) return 3;
    if (entry->call(NULL, &out) != LMX_OK || out != SQLITE_VERSION_NUMBER) return 4;
    printf("%s = %ld\n", entry->name, out);
    return 0;
}
