/* The host supplies UTF-8 fields directly to install.api. The command
   line belongs to the host process, especially on Windows. */
#define LMX_LOADER_EXPORT
#include "lmx_loader.h"
#include <stddef.h>

struct li_request {
    const char *args[4];
    int online, consent;
};
static const struct li_request *li_current;
static char *li_arg(int n) { return (char *)li_current->args[n]; }
static int li_online(void) { return li_current->online; }
static int li_consent(void) { return li_current->consent; }

#define main li_generated_main
#include "embedded.c"
#undef main

static int li_call(const struct li_request *request)
{
    char *args[] = {"lmx-loader", NULL};
    int result;
    if (li_current) return 2;
    li_current = request;
    result = li_generated_main(1, args);
    li_current = NULL;
    return result;
}

int lmx_loader_check(void)
{
    const struct li_request request = {{NULL, NULL, NULL, NULL}, 0, 0};
    return li_call(&request);
}

int lmx_loader_apply(const char *action, const char *name, const char *version,
                     const char *folder, int online, int consent)
{
    const struct li_request request = {{action, name, version, folder}, online, consent};
    if (!action) return 2;
    return li_call(&request);
}
