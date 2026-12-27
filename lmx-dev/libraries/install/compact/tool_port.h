#ifndef LMX_TOOL_CHECK_PORT
#define LMX_TOOL_CHECK_PORT
#include <stdio.h>
#include <string.h>
#ifdef _WIN32
#include <direct.h>
#define LC_MK(dir) _mkdir(dir)
#define LC_RM(dir) _rmdir(dir)
#define LC_TOOL "lmx.exe"
#else
#include <sys/stat.h>
#include <unistd.h>
#define LC_MK(dir) mkdir(dir,0700)
#define LC_RM(dir) rmdir(dir)
#define LC_TOOL "lmx"
#endif

/* Only run the translator beside this checker. No PATH search. */
static char *lc_tool(char *self)
{
    char *end = strrchr(self, '/');
#ifdef _WIN32
    char *back = strrchr(self, '\\');
    if (back && (!end || back > end)) end = back;
#endif
    if (!end || end - self + 1 + sizeof LC_TOOL > 4096) return NULL;
    strcpy(end + 1, LC_TOOL);
    return self;
}
#endif
