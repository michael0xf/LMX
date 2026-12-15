#include <stdio.h>
#include <string.h>

#include "l2src/lmx_call.lm1.h"
#include "l2src/lmx_gc.lm1.h"
#include "l2src/lmx_graph.lm1.h"
#include "l2src/lmx_graph_run.lm1.h"
#include "l2src/lmx_thread.lm1.h"

static Lmx *find_method(LmxGraph *graph, Lmx *scope, const char *name)
{
    return lmx_graph_resolve(graph, scope, lmx_graph_intern(name, strlen(name)));
}

static Lmx *replace_variant(LmxArena *arena, Lmx *method, Lmx *replacement)
{
    Lmx *old = lmx_native_variant(arena, method);
    Lmx *descriptor = lmx_native_descriptor(arena, replacement);
    if (old == NULL || descriptor == NULL)
        return NULL;
    /* The instance inherits its original descriptor from the declaration. */
    if (lmx_native_bind(arena, method, descriptor) != 0
        || lmx_native_bind(arena, method->parent, descriptor) != 0
        || lmx_native_variant(arena, method) == old)
        return NULL;
    return old;
}

/* Invoked on entry to first(), after the enclosing call's precheck. */
int fixture_replace_nested_variants(LmxArena *arena, Lmx *first)
{
    LmxGraph *graph = arena->graph_metadata;
    Lmx *declaration = first->parent;
    Lmx *scope = declaration->parent;
    Lmx *later = find_method(graph, scope, "later");
    Lmx *outer = find_method(graph, scope, "outer");
    Lmx *later_replacement = find_method(graph, scope, "replacement_later");
    Lmx *outer_replacement = find_method(graph, scope, "replacement_outer");
    if (later == NULL || outer == NULL || later_replacement == NULL || outer_replacement == NULL)
        return 1;
    Lmx *old_later = replace_variant(arena, later, later_replacement);
    Lmx *old_outer = replace_variant(arena, outer, outer_replacement);
    if (old_later == NULL || old_outer == NULL)
        return 2;

    Lmx *orphan = lmx_graph_lmx(graph, NULL, 1U);
    if (orphan == NULL || lmx_range_cell_pool(arena, orphan) == NULL)
        return 3;
    LmxThread *thread = lmx_thread_current();
    if (thread == NULL || arena->simple != 0U
        || lmx_gc_collect(arena, thread) != LMX_GC_OK
        || lmx_range_cell_pool(arena, orphan) != NULL)
        return 4;

    printf("VARIANTS-AFTER-SWEEP %d %d\n",
           lmx_range_cell_pool(arena, old_later) != NULL,
           lmx_range_cell_pool(arena, old_outer) != NULL);
    return 0;
}
