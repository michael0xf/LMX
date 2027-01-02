#include <event2/buffer.h>
#include <event2/event.h>

struct counts { int calls; int added; int deleted; };
static void count(struct evbuffer *buffer, const struct evbuffer_cb_info *change, void *arg)
{
    struct counts *c = arg;
    ++c->calls;
    c->added += change->n_added;
    c->deleted += change->n_deleted;
}

int lmx_deferred_check(void)
{
    struct event_base *base = event_base_new();
    struct evbuffer *b = evbuffer_new();
    struct counts c = {0};
    int ok = base && b && evbuffer_add_cb(b, count, &c) &&
             evbuffer_defer_callbacks(b, base) == 0 &&
             evbuffer_add(b, "ab", 2) == 0 && evbuffer_add(b, "c", 1) == 0 &&
             !c.calls && event_base_loop(base, EVLOOP_NONBLOCK) == 0 &&
             c.calls == 1 && c.added == 3 && !c.deleted &&
             event_base_loop(base, EVLOOP_NONBLOCK) == 1 &&
             evbuffer_drain(b, 2) == 0 && c.calls == 1 &&
             event_base_dispatch(base) == 0 && c.calls == 2 && c.deleted == 2;
    if (b) evbuffer_free(b);
    if (base) event_base_free(base);
    return ok;
}
