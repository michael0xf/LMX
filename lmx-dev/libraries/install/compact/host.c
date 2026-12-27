/* The host supplies UTF-8 fields directly to install.api. The command
   line belongs to the host process, especially on Windows. */
#define LMX_LOADER_EXPORT
#include "lmx_loader.h"
#include <stddef.h>

struct li_request {
    const char *args[4];
    int online, consent;
};
static __thread const struct li_request *li_current;
static char *li_arg(int n) { return (char *)li_current->args[n]; }
static int li_online(void) { return li_current->online; }
static int li_consent(void) { return li_current->consent; }

/* The root, its children and the LMX TLS block belong to a context.
   The view of an active host call belongs only to its calling OS thread. */
struct li_session {
    void *root, *state;
    const void *source;
    size_t length;
    char *reply;
    int closing, settling;
};
static __thread struct li_session *li_port;
static int li_mode_request(void) { return !li_port ? 0 : li_port->closing ? 2 : 1; }
static char *li_message_bytes(void) { return (char *)li_port->source; }
static size_t li_message_length(void) { return li_port->length; }
static void li_reply(char *reply) { li_port->reply = reply; }

static int li_tls_ready;
#include "lmx_kernel_api.h"
#include "../../api/column.h"
#define main li_generated_main
#include "embedded.c"
#undef main

/* One immutable key names independent OS thread slots, including those
   of child actors. Never replace it while another root is running. */
static void __attribute__((constructor)) li_init(void)
{
    li_tls_ready = ak_env() == 0 && ak_tls() == 0;
}

static void __attribute__((destructor)) li_fini(void)
{
#if defined(_WIN32) && defined(__x86_64__)
    if (lm_env_vector) {
        char **slot;
        for (slot = lm_env_vector; *slot; ++slot) free(*slot);
        free(lm_env_vector);
    }
    if (li_tls_ready) TlsFree(lm_tls_key);
#else
    if (li_tls_ready) pthread_key_delete(lm_tls_key);
#endif
}

static int li_call(const struct li_request *request)
{
    char *args[] = {"lmx-loader", NULL};
    int result;
    if (!li_tls_ready || ak_get()) return 2;
    li_current = request;
    result = li_generated_main(1, args);
    li_current = NULL;
    if (ak_get()) ak_free_tls();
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
