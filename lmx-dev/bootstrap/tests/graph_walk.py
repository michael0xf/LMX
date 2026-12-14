"""A C walk of the built source graph, a tool check of its construction: dump_graph(c_source) gives the program that
builds the graph and prints it, without running the entry.

Each slot prints its names, its TYPE description and its value: a Structure with its slots, an Array or a record with
its bytes, a pointer into the arena with what it points to.  The comments and the owner statics follow; a Structure is
referred to by its number in the walk.
"""
from __future__ import annotations

import re

_WALK = r'''
typedef struct LmDumpName { void **slot; const char *name; } LmDumpName;
static LmDumpName *lm_dump_names;
static const Lmx **lm_dump_nodes;
static size_t lm_dump_name_count, lm_dump_node_count, lm_dump_node_room;

static int lm_dump_name_order(const void *a, const void *b) {
    const LmDumpName *left = (const LmDumpName *)a, *right = (const LmDumpName *)b;
    uintptr_t x = (uintptr_t)left->slot, y = (uintptr_t)right->slot;
    if (x != y) return x < y ? -1 : 1;
    return strcmp(left->name, right->name);
}

static TypeRef lm_dump_type_of(const void *value) {
    TypeRef type;
    memcpy(&type, (const unsigned char *)value - sizeof(TypeRef), sizeof type);
    return type;
}

static size_t lm_dump_number(const Lmx *description, size_t field) { return *(const size_t *)description->storage[field]; }

static int lm_dump_in_arena(const LmContext *e, const void *address) {
    const LmChunk *chunk;
    for (chunk = e->message.first; chunk; chunk = chunk->next)
        if ((const unsigned char *)address >= chunk->bytes && (const unsigned char *)address < chunk->bytes + chunk->capacity)
            return 1;
    return 0;
}

static void lm_dump_type(const LmContext *e, TypeRef type, int depth) {
    const Lmx *target;
    size_t i, rank;
    if (!type) { printf("none"); return; }
    printf("%s/%zu/%zu", (const char *)type->storage[0], lm_dump_number(type, 1), lm_dump_number(type, 2));
    rank = lm_dump_number(type, 4);
    for (i = 0; i < rank; ++i) printf("[%zu]", *(const size_t *)((const Lmx *)type->storage[5])->storage[i]);
    target = *(const Lmx *const *)type->storage[3];
    if (!target || depth > 6) return;
    printf(">");
    if (lm_dump_type_of(target) == e->meta) lm_dump_type(e, target, depth + 1);
    else printf("object/%zu", target->length);
}

static void lm_dump_bytes(const void *data, size_t count) {
    size_t i;
    for (i = 0; i < count; ++i) printf("%02x", ((const unsigned char *)data)[i]);
}

static size_t lm_dump_node(const Lmx *node) {
    if (lm_dump_node_count == lm_dump_node_room) {
        lm_dump_node_room = lm_dump_node_room ? 2 * lm_dump_node_room : 1024;
        lm_dump_nodes = (const Lmx **)realloc((void *)lm_dump_nodes, lm_dump_node_room * sizeof *lm_dump_nodes);
        if (!lm_dump_nodes) exit(70);
    }
    lm_dump_nodes[lm_dump_node_count] = node;
    return lm_dump_node_count++;
}

static long long lm_dump_find(const Lmx *node) {
    size_t i;
    for (i = 0; i < lm_dump_node_count; ++i) if (lm_dump_nodes[i] == node) return (long long)i;
    return -1;
}

static void lm_dump_names_of(void **slot) {
    size_t low = 0, high = lm_dump_name_count;
    while (low < high) {
        size_t middle = low + (high - low) / 2;
        if ((uintptr_t)lm_dump_names[middle].slot < (uintptr_t)slot) low = middle + 1;
        else high = middle;
    }
    for (; low < lm_dump_name_count && lm_dump_names[low].slot == slot; ++low) printf(" '%s'", lm_dump_names[low].name);
}

static void lm_dump_value(const LmContext *e, const void *value, int depth) {
    TypeRef type;
    const char *kind;
    size_t size, i;
    if (!value) { printf(" empty\n"); return; }
    type = lm_dump_type_of(value);
    if (type == e->name_type) { printf(" name\n"); return; }
    printf(" ");
    lm_dump_type(e, type, 0);
    kind = (const char *)type->storage[0];
    size = lm_dump_number(type, 1);
    if (strcmp(kind, "Array") == 0) {
        const Lmx *array = (const Lmx *)value;
        TypeRef element = *(const Lmx *const *)type->storage[3];
        printf(" length %zu ", array->length);
        if (strcmp((const char *)element->storage[0], "pointer") == 0) {
            /* pointers into this program's constants: their strings, not their addresses */
            for (i = 0; i < array->length; ++i) {
                const char *text = ((const char *const *)array->storage)[i];
                printf("'%s' ", text ? text : "(null)");
            }
        } else {
            lm_dump_bytes(array->storage, array->length * lm_dump_number(element, 1));
        }
        printf("\n");
    } else if (size == sizeof(Lmx)) {
        const Lmx *node = (const Lmx *)value;
        printf(" #%zu of #%lld length %zu\n", lm_dump_node(node), lm_dump_find(node->parent), node->length);
        for (i = 0; i < node->length && depth < 200; ++i) {
            printf("%*s%zu", depth + 1, "", i);
            lm_dump_names_of(&node->storage[i]);
            lm_dump_value(e, node->storage[i], depth + 1);
        }
    } else if (strcmp(kind, "pointer") == 0 && *(void *const *)value && lm_dump_in_arena(e, *(void *const *)value)) {
        const void *address = *(void *const *)value;
        TypeRef pointee = lm_dump_type_of(address);
        printf(" ->");
        if (strcmp((const char *)pointee->storage[0], "Array") == 0) {
            /* a string given to a pointer: a record of the bytes under their [n] TYPE, not an Array node */
            size_t count = *(const size_t *)((const Lmx *)pointee->storage[5])->storage[0];
            printf(" ");
            lm_dump_type(e, pointee, 0);
            printf(" ");
            lm_dump_bytes(address, count * lm_dump_number(*(const Lmx *const *)pointee->storage[3], 1));
            printf("\n");
        } else {
            lm_dump_value(e, address, depth + 1);
        }
    } else if (strcmp(kind, "ldouble") == 0 || (size == sizeof(long double) && strstr(kind, "Float"))) {
        /* the value: the padding bytes of a long double are not part of it */
        printf(" %La\n", *(const long double *)value);
    } else {
        printf(" ");
        lm_dump_bytes(value, size);
        printf("\n");
    }
}

static void lm_dump_graph(LmContext *e) {
    size_t i;
    lm_dump_name_count = e->names->length;
    lm_dump_names = (LmDumpName *)calloc(lm_dump_name_count ? lm_dump_name_count : 1, sizeof *lm_dump_names);
    if (!lm_dump_names) exit(70);
    for (i = 0; i < lm_dump_name_count; ++i) {
        const Lmx *row = (const Lmx *)e->names->storage[i];
        lm_dump_names[i].slot = *(void ***)row->storage[0];
        lm_dump_names[i].name = (const char *)row->storage[1];
    }
    qsort(lm_dump_names, lm_dump_name_count, sizeof *lm_dump_names, lm_dump_name_order);
    printf("root");
    lm_dump_value(e, e->root, 0);
    for (i = 0; i < e->comments->length; ++i) {
        const Lmx *row = (const Lmx *)e->comments->storage[i];
        const Lmx *text = (const Lmx *)row->storage[7];
        printf("comment of #%lld at %zu placement %zu %s:%zu:%zu offset %zu ordinal %zu '%.*s'\n",
               lm_dump_find(*(const Lmx *const *)row->storage[0]), *(const size_t *)row->storage[1],
               *(const size_t *)row->storage[2], (const char *)row->storage[3], *(const size_t *)row->storage[5],
               *(const size_t *)row->storage[6], *(const size_t *)row->storage[4], *(const size_t *)row->storage[8],
               (int)text->length, (const char *)text->storage);
    }
}
'''


def dump_graph(c_source: str) -> str:
    """The translated program with its entry replaced by the walk of the graph it builds."""
    owners = re.findall(r"^static Lmx \*(lm_o_\d+);$", c_source, re.M)
    walk = _WALK + "static void lm_dump_owners(void) {\n" + "".join(
        f'    printf("{name} #%lld\\n", lm_dump_find({name}));\n' for name in owners) + "}\n"
    start = "static int lm_R0(void) {"
    build = "    lm_build_graph(e);\n"
    assert c_source.count(start) == 1 and c_source.count(build) == 1, "the program has no single root entry"
    c_source = c_source.replace(start, walk + start)
    return c_source.replace(build, build + "    lm_dump_graph(e);\n    lm_dump_owners();\n    return 0;\n")
