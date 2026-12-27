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

#include "../../api/column.h"
#define main li_generated_main
#include "embedded.c"
#undef main

/* The API and the loader both enter the generated kernel. Reject a
   concurrent or recursive entry before touching its shared state. */
static unsigned char li_busy;

static int li_try_lock(void)
{
    return !__atomic_test_and_set(&li_busy, __ATOMIC_ACQUIRE);
}

static void li_unlock(void)
{
    __atomic_clear(&li_busy, __ATOMIC_RELEASE);
}

static int li_call(const struct li_request *request)
{
    char *args[] = {"lmx-loader", NULL};
    int result;
    if (!li_try_lock()) return 2;
    li_current = request;
    result = li_generated_main(1, args);
    li_current = NULL;
    li_unlock();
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

/* The document API shares the generated kernel with the loader. */
#ifdef _WIN32
#define LMX_API __declspec(dllexport)
#else
#define LMX_API __attribute__((visibility("default")))
#endif
#include "lmx.h"
#include "../../api/api.inc"
