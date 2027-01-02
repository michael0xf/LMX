/* Single-owner, in-memory libevent backend. Only evbuffer deferred callbacks
 * are registered. The host owns polling and timing, and calls event_base_loop
 * to run queued work. There is no blocking wait on a host event descriptor. */
struct event_base *event_base_new(void)
{
    struct event_base *base = calloc(1, sizeof(*base));
    if (!base) return NULL;
    base->activequeues = calloc(1, sizeof(*base->activequeues));
    if (!base->activequeues) {
        free(base);
        return NULL;
    }
    TAILQ_INIT(base->activequeues);
    base->nactivequeues = 1;
    return base;
}

int event_base_get_npriorities(struct event_base *base)
{
    return base ? base->nactivequeues : 0;
}

int event_deferred_cb_schedule_(struct event_base *base, struct event_callback *cb)
{
    if (cb->evcb_flags & EVLIST_ACTIVE) return 0;
    cb->evcb_flags |= EVLIST_ACTIVE;
    TAILQ_INSERT_TAIL(base->activequeues, cb, evcb_active_next);
    ++base->event_count_active;
    return 1;
}

void event_deferred_cb_cancel_(struct event_base *base, struct event_callback *cb)
{
    if (!(cb->evcb_flags & EVLIST_ACTIVE)) return;
    TAILQ_REMOVE(base->activequeues, cb, evcb_active_next);
    cb->evcb_flags &= ~EVLIST_ACTIVE;
    --base->event_count_active;
}

int event_base_loop(struct event_base *base, int flags)
{
    if (!base || base->running_loop || flags & ~(EVLOOP_NONBLOCK | EVLOOP_ONCE))
        return -1;
    if (TAILQ_EMPTY(base->activequeues)) return 1;
    base->running_loop = 1;
    do {
        int n = base->event_count_active;
        struct event_callback *cb;
        while (n-- > 0 && (cb = TAILQ_FIRST(base->activequeues))) {
            event_deferred_cb_cancel_(base, cb);
            cb->evcb_cb_union.evcb_selfcb(cb, cb->evcb_arg);
        }
    } while (!flags && !TAILQ_EMPTY(base->activequeues));
    base->running_loop = 0;
    return 0;
}

int event_base_dispatch(struct event_base *base)
{
    return event_base_loop(base, 0);
}

void event_base_free(struct event_base *base)
{
    if (!base || base->running_loop) return;
    struct event_callback *cb;
    while ((cb = TAILQ_FIRST(base->activequeues))) {
        event_deferred_cb_cancel_(base, cb);
        /* Balance the temporary evbuffer reference acquired on schedule. */
        if (cb->evcb_cb_union.evcb_selfcb == evbuffer_deferred_callback)
            evbuffer_free(cb->evcb_arg);
    }
    free(base->activequeues);
    free(base);
}
