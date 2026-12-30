#ifndef NC_DB_CATALOGUE_H
#define NC_DB_CATALOGUE_H
#include <crt0.h>
#include <limits.h>
#include <port_links.h>
#include <sodium/core.h>
#include <sys/stat.h>

/* The two DOS screens share one graph. Slot 2 is Commander's existing
   stand-alone catalogue slot. Slot 3 is the portable registry. */
static int nc_db_profile_file(char *out,const char *name)
{
    return nc_data_file(out,4096,name);
}
static int nc_db_regular(const char *name)
{
    CmdFsStat st;
    return !lstat(name,&st) && S_ISREG(st.st_mode) && st.st_size>=100;
}
static char *nc_db_catalogue(int slot)
{
    static char result[8192];
    if (slot==3)
        return nc_db_profile_file(result,"RIGHTS.DB") && nc_db_regular(result) ? result : NULL;
    if (slot!=2 || !__dos_argv0 || !*__dos_argv0) return NULL;
    if (!realpath(__dos_argv0,result)) return NULL;
    char *slash=strrchr(result,'/');
    if (!slash || slash-result>=4096-(int)sizeof "/LMX.DB") return NULL;
    strcpy(slash,"/LMX.DB");
    return nc_db_regular(result)?result:NULL;
}
#endif
