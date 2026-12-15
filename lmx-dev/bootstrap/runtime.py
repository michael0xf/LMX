"""C99 lowering support emitted into the standalone translation unit.

There is no evaluator or bytecode here. Native methods emitted by compiler.py
operate on C locals and on the single source graph. The graph's records share
one source graph; native callback activations own separate allocation arenas.
"""

_CORE_PART_0 = r'''
#ifndef _POSIX_C_SOURCE
#define _POSIX_C_SOURCE 200809L
#endif
#include <stddef.h>
#include <stdint.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <limits.h>
#include <math.h>

#if defined(LMX_CALLBACKS) && defined(_WIN32)
#include <windows.h>
#endif

static void lmx_count_allocation(void);

typedef struct Lmx Lmx;
typedef const Lmx *TypeRef;
struct Lmx { Lmx *parent; size_t length; void **storage; };
'''

_CORE_PART_1 = r'''typedef union LmAlignment { long double ld; void *p; long long n; } LmAlignment;
typedef struct LmChunk {
    struct LmChunk *next;
    size_t used;
    size_t capacity;
    LmAlignment alignment;
    unsigned char bytes[];
} LmChunk;
typedef struct LmMessage { LmChunk *first; LmChunk *last; } LmMessage;
/* Temporary dynamic-call storage is separate from graph and durable records.
   The payload is a malloc object with no declared character-array type. */
typedef struct LmCallChunk {
    struct LmCallChunk *next;
    void *payload;
    size_t used;
    size_t capacity;
} LmCallChunk;
typedef struct LmCallMark { LmCallChunk *chunk; size_t used; } LmCallMark;
typedef struct LmActivation {
    const Lmx *owner;
    unsigned char lazy;
} LmActivation;
#ifndef LM_CELLS
#define LM_CELLS 1      /* a program writes the number of its DATA owners before this */
#endif
typedef struct LmContext {
    LmMessage message;
    LmCallChunk *call_first;
    LmCallChunk *call_current;
    struct LmContext *canonical;
    int sealed;
    Lmx *root;
    Lmx *types;
    Lmx *names;
'''

_CORE_PART_2 = r'''    Lmx *comments;
    Lmx *native;
    Lmx *requirements;
    Lmx *reserves;
    Lmx *strings;
    Lmx *type_index;
    size_t *reserve_count;
    size_t *string_count;
    size_t *type_count;
    LmActivation *cells[LM_CELLS];   /* the running DATA frame of each owner, or none */
    TypeRef meta;
    TypeRef structure_type;
    TypeRef size_type;
    TypeRef pointer_type;
    TypeRef name_type;
} LmContext;

#define LM_ALIGN(T) offsetof(struct { char pad; T value; }, value)

static void lm_fail(const char *message) {
    fprintf(stderr, "LMX: %s\n", message);
    exit(70);
}

/* No context shares mutable state with another: each owns its chunks, and the
   canonical TYPE and string tables are only read once the start has sealed them. */
static void lm_outside_set(const char *what, const char *name, const char *target) {
    fprintf(stderr, "LMX: %s '%s'%s%s%s is outside the set the translation created at the start\n",
            what, name, target ? " of '" : "", target ? target : "", target ? "'" : "");
    exit(70);
}

/* Push a single dynamically selected call. On pop its storage can be reused;
   chunks remain owned by this context until it is destroyed. */
static void *lm_call_push(LmContext *context, size_t size, size_t alignment, LmCallMark *mark) {
    LmCallChunk *chunk = context->call_current;
    size_t offset, capacity, padding;
    uintptr_t start;
    if (!size || !alignment || size > SIZE_MAX - (alignment - 1)) lm_fail("call storage size overflow");
    mark->chunk = chunk;
    mark->used = chunk ? chunk->used : 0;
    if (!chunk) {
        chunk = context->call_first;
        if (chunk) chunk->used = 0;
    }
    for (;;) {
        if (chunk) {
            start = (uintptr_t)((unsigned char *)chunk->payload + chunk->used);
            padding = (alignment - start % alignment) % alignment;
            if (padding <= chunk->capacity - chunk->used &&
                    size <= chunk->capacity - chunk->used - padding) {
                offset = chunk->used + padding;
                chunk->used = offset + size;
                context->call_current = chunk;
                return (unsigned char *)chunk->payload + offset;
            }
            if (chunk->next) {
                chunk = chunk->next;
                chunk->used = 0;
                continue;
            }
        }
        capacity = size + alignment - 1;
        if (capacity < 65536) capacity = 65536;
        LmCallChunk *fresh = (LmCallChunk *)malloc(sizeof *fresh);
        if (!fresh) lm_fail("out of memory for call stack");
        lmx_count_allocation();
        fresh->payload = malloc(capacity);
        if (!fresh->payload) { free(fresh); lm_fail("out of memory for call stack"); }
        lmx_count_allocation();
        fresh->next = NULL;
        fresh->used = 0;
        fresh->capacity = capacity;
        if (chunk) chunk->next = fresh;
        else context->call_first = fresh;
        chunk = fresh;
    }
}

static void lm_call_pop(LmContext *context, const LmCallMark *mark) {
    if (mark->chunk) mark->chunk->used = mark->used;
    context->call_current = mark->chunk;
}

static void *lm_allocate_bytes(LmContext *context, size_t bytes, size_t alignment, size_t prefix) {
    LmChunk *chunk;
    size_t offset = 0, capacity;
    uintptr_t start;
    if (alignment < sizeof(TypeRef) && prefix) alignment = sizeof(TypeRef);
    if (!alignment || bytes > SIZE_MAX - alignment - prefix) lm_fail("record size overflow");
    /* the chunk now filled, then the ones a rewind left after it, each filled again from its start */
    for (chunk = context->message.last; chunk; chunk = chunk->next) {
        if (chunk != context->message.last) {
            chunk->used = 0;
            context->message.last = chunk;
        }
        start = (uintptr_t)(chunk->bytes + chunk->used + prefix);
        offset = chunk->used + prefix + (alignment - start % alignment) % alignment;
        if (offset <= chunk->capacity && bytes <= chunk->capacity - offset) break;
    }
    if (!chunk) {
        capacity = bytes + alignment + prefix;
        if (capacity < 65536) capacity = 65536;
        if (capacity > SIZE_MAX - offsetof(LmChunk, bytes)) lm_fail("arena size overflow");
        chunk = (LmChunk *)malloc(offsetof(LmChunk, bytes) + capacity);
        if (!chunk) lm_fail("out of memory");
        lmx_count_allocation();
        chunk->next = NULL;
        chunk->used = 0;
        chunk->capacity = capacity;
        if (context->message.last) context->message.last->next = chunk;
        else context->message.first = chunk;
        context->message.last = chunk;
        start = (uintptr_t)(chunk->bytes + prefix);
        offset = prefix + (alignment - start % alignment) % alignment;
    }
    chunk->used = offset + bytes;
    return chunk->bytes + offset;
}

static void *lm_record(LmContext *context, TypeRef type, size_t size,
                       size_t alignment, const void *value) {
    unsigned char *p = (unsigned char *)lm_allocate_bytes(context, size, alignment, sizeof(TypeRef));
    memcpy(p - sizeof(TypeRef), &type, sizeof type);
    if (size && value) memcpy(p, value, size);
    /* For absence this is the empty payload boundary, not a readable T place.
       The prefix is still at the same relative address for every record. */
    return (void *)p;
}

static void *lm_backing(LmContext *context, size_t size, size_t alignment, const void *value) {
    void *bytes = lm_allocate_bytes(context, size, alignment, 0);
    if (size && value) memcpy(bytes, value, size);
    return bytes;
}

static Lmx *lm_structure(LmContext *context, TypeRef type, Lmx *parent, size_t count) {
    Lmx value;
    value.parent = parent;
    value.length = count;
    if (count > SIZE_MAX / sizeof(void *)) lm_fail("slot count overflow");
    value.storage = count ? (void **)lm_backing(context,
                                              count * sizeof(void *), LM_ALIGN(void *), NULL) : NULL;
    if (count) memset(value.storage, 0, count * sizeof(void *));
    return (Lmx *)lm_record(context, type, sizeof value, LM_ALIGN(Lmx), &value);
}

static char *lm_text(LmContext *context, const char *text) {
    size_t n = strlen(text) + 1;
    return (char *)lm_backing(context, n, LM_ALIGN(char), text);
}

static size_t lm_hash_text(const char *text) {
    size_t hash = (size_t)2166136261u;
    const unsigned char *p = (const unsigned char *)text;
    while (*p) { hash ^= (size_t)*p++; hash *= (size_t)16777619u; }
    return hash;
}

static size_t lm_hash_address(const void *address) {
    uintptr_t value = (uintptr_t)address;
    value ^= value >> 7;
    value *= (uintptr_t)0x9e3779b1u;
    value ^= value >> 11;
    return (size_t)value;
}

/* The entries of the methods a typed reference can hold, by the method's Structure: filled at the start, read only
   after it, one hash access per call. */
typedef struct LmEntry { const Lmx *target; const void *call; } LmEntry;

static void lm_entry_put(LmEntry *table, size_t mask, const Lmx *target, const void *call) {
    size_t index = lm_hash_address(target) & mask;
    while (table[index].target && table[index].target != target) index = (index + 1) & mask;
    table[index].target = target;
    table[index].call = call;
}

static const void *lm_entry(const LmEntry *table, size_t mask, const Lmx *target) {
    size_t index = lm_hash_address(target) & mask;
    while (table[index].target) {
        if (table[index].target == target) return table[index].call;
        index = (index + 1) & mask;
    }
    lm_fail("method reference has no admitted native entry");
    return NULL;
}

static char *lm_intern(LmContext *context, const char *text) {
    Lmx *table;
    size_t index, i, capacity;
    void **slots;
    context = context->canonical;
    table = context->strings;
    index = lm_hash_text(text) % table->length;
    while (table->storage[index]) {
        if (strcmp((char *)table->storage[index], text) == 0)
            return (char *)table->storage[index];
        index = (index + 1) % table->length;
    }
    if (context->sealed) lm_outside_set("the string", text, NULL);
    if ((*context->string_count + 1) > table->length / 2) {
        if (table->length > SIZE_MAX / 2 / sizeof(void *)) lm_fail("name table overflow");
        capacity = table->length * 2;
        slots = (void **)lm_backing(context,
                                   capacity * sizeof(void *), LM_ALIGN(void *), NULL);
        memset(slots, 0, capacity * sizeof(void *));
        for (i = 0; i < table->length; ++i) if (table->storage[i]) {
            index = lm_hash_text((char *)table->storage[i]) % capacity;
            while (slots[index]) index = (index + 1) % capacity;
            slots[index] = table->storage[i];
        }
        table->storage = slots;
        table->length = capacity;
    }
    index = lm_hash_text(text) % table->length;
    while (table->storage[index]) {
        if (strcmp((char *)table->storage[index], text) == 0)
            return (char *)table->storage[index];
        index = (index + 1) % table->length;
    }
    table->storage[index] = lm_text(context, text);
    ++*context->string_count;
    return (char *)table->storage[index];
}

static size_t *lm_reserve_slot(LmContext *context, Lmx *owner, size_t initial) {
    Lmx *table = context->reserves;
    Lmx *row;
    size_t index, i, capacity;
    void **slots;
    if ((*context->reserve_count + 1) > table->length / 2) {
        if (table->length > SIZE_MAX / 2 / sizeof(void *)) lm_fail("reserve table overflow");
        capacity = table->length * 2;
        slots = (void **)lm_backing(context,
                                   capacity * sizeof(void *), LM_ALIGN(void *), NULL);
        memset(slots, 0, capacity * sizeof(void *));
        for (i = 0; i < table->length; ++i) if (table->storage[i]) {
            row = (Lmx *)table->storage[i];
            index = lm_hash_address(*(Lmx **)row->storage[0]) % capacity;
            while (slots[index]) index = (index + 1) % capacity;
            slots[index] = row;
        }
        table->storage = slots;
        table->length = capacity;
    }
    index = lm_hash_address(owner) % table->length;
    while (table->storage[index]) {
        row = (Lmx *)table->storage[index];
        if (*(Lmx **)row->storage[0] == owner) return (size_t *)row->storage[1];
        index = (index + 1) % table->length;
    }
    row = lm_structure(context, context->structure_type, table, 2);
    row->storage[0] = lm_record(context, context->pointer_type, sizeof owner, LM_ALIGN(void *), &owner);
    row->storage[1] = lm_record(context, context->size_type, sizeof initial, LM_ALIGN(size_t), &initial);
    table->storage[index] = row;
    ++*context->reserve_count;
    return (size_t *)row->storage[1];
}

static void lm_append(LmContext *context, Lmx *list, void *value) {
    size_t old = list->length;
    size_t *reserve = lm_reserve_slot(context, list, old);
    size_t capacity;
    void **slots;
    if (old >= SIZE_MAX / sizeof(void *) - 1) lm_fail("table size overflow");
    if (old == *reserve) {
        capacity = old < 8 ? 8 : old * 2;
        if (capacity < old || capacity > SIZE_MAX / sizeof(void *)) lm_fail("table size overflow");
        slots = (void **)lm_backing(context,
                                   capacity * sizeof(void *), LM_ALIGN(void *), NULL);
        if (old) memcpy(slots, list->storage, old * sizeof(void *));
        list->storage = slots;
        *reserve = capacity;
    }
    list->storage[old] = value;
    list->length = old + 1;
}

/* The TYPE index is an AVL tree of ordinary Lmx records.  Its node storage
   has one fixed size, so interning a new backing-buffer type cannot recursively
   resize the index that is needed to describe that same backing allocation. */
static Lmx *lm_type_child(const Lmx *node, size_t side) {
    return node ? *(Lmx **)node->storage[side] : NULL;
}

static void lm_type_set_child(Lmx *node, size_t side, Lmx *child) {
    *(Lmx **)node->storage[side] = child;
}

static size_t lm_type_height(const Lmx *node) {
    return node ? *(size_t *)node->storage[3] : 0;
}

static void lm_type_height_update(Lmx *node) {
    size_t left = lm_type_height(lm_type_child(node, 1));
    size_t right = lm_type_height(lm_type_child(node, 2));
    *(size_t *)node->storage[3] = 1 + (left > right ? left : right);
}

static Lmx *lm_type_rotate_left(Lmx *node) {
    Lmx *next = lm_type_child(node, 2);
    lm_type_set_child(node, 2, lm_type_child(next, 1));
    lm_type_set_child(next, 1, node);
    lm_type_height_update(node);
    lm_type_height_update(next);
    return next;
}

static Lmx *lm_type_rotate_right(Lmx *node) {
    Lmx *next = lm_type_child(node, 1);
    lm_type_set_child(node, 1, lm_type_child(next, 2));
    lm_type_set_child(next, 2, node);
    lm_type_height_update(node);
    lm_type_height_update(next);
    return next;
}

static int lm_compare_size(size_t left, size_t right) {
    return left < right ? -1 : left > right ? 1 : 0;
}

static int lm_type_compare(const Lmx *description, const char *name, size_t size,
                           size_t alignment, TypeRef target, size_t rank, const size_t *shape) {
    int comparison = strcmp((char *)description->storage[0], name);
    size_t i;
    const Lmx *dimensions = (const Lmx *)description->storage[5];
    if (comparison) return comparison;
    comparison = lm_compare_size(*(size_t *)description->storage[1], size);
    if (comparison) return comparison;
    comparison = lm_compare_size(*(size_t *)description->storage[2], alignment);
    if (comparison) return comparison;
    if ((uintptr_t)*(TypeRef *)description->storage[3] != (uintptr_t)target)
        return (uintptr_t)*(TypeRef *)description->storage[3] < (uintptr_t)target ? -1 : 1;
    comparison = lm_compare_size(*(size_t *)description->storage[4], rank);
    if (comparison) return comparison;
    for (i = 0; i < rank; ++i) {
        comparison = lm_compare_size(*(size_t *)dimensions->storage[i], shape[i]);
        if (comparison) return comparison;
    }
    return 0;
}

static int lm_type_compare_descriptions(const Lmx *left, const Lmx *right) {
    int comparison = strcmp((char *)left->storage[0], (char *)right->storage[0]);
    size_t i, left_rank, right_rank;
    const Lmx *left_dimensions = (const Lmx *)left->storage[5];
    const Lmx *right_dimensions = (const Lmx *)right->storage[5];
    if (comparison) return comparison;
    for (i = 1; i <= 2; ++i) {
        comparison = lm_compare_size(*(size_t *)left->storage[i], *(size_t *)right->storage[i]);
        if (comparison) return comparison;
    }
    if ((uintptr_t)*(TypeRef *)left->storage[3] != (uintptr_t)*(TypeRef *)right->storage[3])
        return (uintptr_t)*(TypeRef *)left->storage[3] < (uintptr_t)*(TypeRef *)right->storage[3] ? -1 : 1;
    left_rank = *(size_t *)left->storage[4];
    right_rank = *(size_t *)right->storage[4];
    comparison = lm_compare_size(left_rank, right_rank);
    if (comparison) return comparison;
    for (i = 0; i < left_rank; ++i) {
        comparison = lm_compare_size(*(size_t *)left_dimensions->storage[i], *(size_t *)right_dimensions->storage[i]);
        if (comparison) return comparison;
    }
    return 0;
}

static Lmx *lm_type_insert_node(Lmx *root, Lmx *node) {
    int comparison;
    size_t left_height, right_height;
    if (!root) return node;
    comparison = lm_type_compare_descriptions((Lmx *)root->storage[0], (Lmx *)node->storage[0]);
    if (!comparison) lm_fail("duplicate canonical TYPE construction");
    if (comparison > 0) lm_type_set_child(root, 1, lm_type_insert_node(lm_type_child(root, 1), node));
    else lm_type_set_child(root, 2, lm_type_insert_node(lm_type_child(root, 2), node));
    lm_type_height_update(root);
    left_height = lm_type_height(lm_type_child(root, 1));
    right_height = lm_type_height(lm_type_child(root, 2));
    if (left_height > right_height + 1) {
        Lmx *left = lm_type_child(root, 1);
        if (lm_type_height(lm_type_child(left, 2)) > lm_type_height(lm_type_child(left, 1)))
            lm_type_set_child(root, 1, lm_type_rotate_left(left));
        return lm_type_rotate_right(root);
    }
    if (right_height > left_height + 1) {
        Lmx *right = lm_type_child(root, 2);
        if (lm_type_height(lm_type_child(right, 1)) > lm_type_height(lm_type_child(right, 2)))
            lm_type_set_child(root, 2, lm_type_rotate_right(right));
        return lm_type_rotate_left(root);
    }
    return root;
}

static void lm_type_publish_node(LmContext *context, Lmx *node) {
    Lmx **root = (Lmx **)context->type_index->storage[0];
    *root = lm_type_insert_node(*root, node);
    ++*context->type_count;
}

static TypeRef lm_type_full(LmContext *context, const char *name, size_t size, size_t alignment,
                            TypeRef target, size_t rank, const size_t *shape) {
    Lmx *node, *description, *dimensions, *empty = NULL;
    size_t i, height = 1;
    context = context->canonical;
    node = *(Lmx **)context->type_index->storage[0];
    while (node) {
        int comparison;
        description = (Lmx *)node->storage[0];
        comparison = lm_type_compare(description, name, size, alignment, target, rank, shape);
        if (!comparison) return description;
        node = lm_type_child(node, comparison > 0 ? 1 : 2);
    }
    if (context->sealed) {
        TypeRef kind = NULL;
        if (target) memcpy(&kind, (const unsigned char *)target - sizeof(TypeRef), sizeof kind);
        lm_outside_set("the TYPE", name, kind == context->meta ? (const char *)target->storage[0] : NULL);
    }
    description = lm_structure(context, context->meta, context->types, 6);
    description->storage[0] = lm_intern(context, name);
    description->storage[1] = lm_record(context, context->size_type, sizeof size, LM_ALIGN(size_t), &size);
    description->storage[2] = lm_record(context, context->size_type, sizeof alignment, LM_ALIGN(size_t), &alignment);
    description->storage[3] = lm_record(context, context->pointer_type, sizeof target, LM_ALIGN(void *), &target);
    description->storage[4] = lm_record(context, context->size_type, sizeof rank, LM_ALIGN(size_t), &rank);
    dimensions = lm_structure(context, context->structure_type, description, rank);
    for (i = 0; i < rank; ++i)
        dimensions->storage[i] = lm_record(context, context->size_type, sizeof(size_t), LM_ALIGN(size_t), &shape[i]);
    description->storage[5] = dimensions;
    node = lm_structure(context, context->structure_type, context->type_index, 4);
    node->storage[0] = description;
    node->storage[1] = lm_record(context, context->pointer_type, sizeof empty, LM_ALIGN(void *), &empty);
    node->storage[2] = lm_record(context, context->pointer_type, sizeof empty, LM_ALIGN(void *), &empty);
    node->storage[3] = lm_record(context, context->size_type, sizeof height, LM_ALIGN(size_t), &height);
    lm_type_publish_node(context, node);
    return description;
}

static TypeRef lm_type(LmContext *context, const char *name, size_t size, size_t alignment) {
    return lm_type_full(context, name, size, alignment, NULL, 0, NULL);
}

static TypeRef lm_type_target(LmContext *context, const char *name, size_t size,
                              size_t alignment, TypeRef target) {
    return lm_type_full(context, name, size, alignment, target, 0, NULL);
}

static TypeRef lm_array_type(LmContext *context, TypeRef element, size_t rank, const size_t *shape) {
    return lm_type_full(context, "Array", sizeof(Lmx), LM_ALIGN(Lmx), element, rank, shape);
}

static TypeRef lm_absent_type(LmContext *context, TypeRef target) {
    return lm_type_target(context, "uninit", 0, 1, target);
}

/* The graph builder registers a VALUE address in the sole address -> name table.
   The slot is only an input convenience; its address is never a key.
   Native generated methods do not look up names. */
static void lm_name_at(LmContext *context, void **slot, char *canonical) {
    void *address = *slot;
    Lmx *row = lm_structure(context, context->structure_type, context->names, 2);
    row->storage[0] = lm_record(context, context->pointer_type, sizeof address, LM_ALIGN(void *), &address);
    row->storage[1] = canonical;
    lm_append(context, context->names, row);
}

static void lm_name(LmContext *context, void **slot, const char *name) {
    lm_name_at(context, slot, lm_intern(context, name));
}

'''

_CORE_PART_3 = r'''static void lm_boot_description(LmContext *context, Lmx *description, const char *name,
                                 size_t size, size_t alignment) {
    size_t zero = 0;
    TypeRef no_target = NULL;
    description->parent = context->types;
    description->length = 6;
    description->storage = (void **)lm_backing(context, 6 * sizeof(void *), LM_ALIGN(void *), NULL);
    description->storage[0] = lm_intern(context, name);
    description->storage[1] = lm_record(context, context->size_type, sizeof size, LM_ALIGN(size_t), &size);
    description->storage[2] = lm_record(context, context->size_type, sizeof alignment, LM_ALIGN(size_t), &alignment);
    description->storage[3] = lm_record(context, context->pointer_type, sizeof no_target, LM_ALIGN(void *), &no_target);
    description->storage[4] = lm_record(context, context->size_type, sizeof zero, LM_ALIGN(size_t), &zero);
    description->storage[5] = lm_structure(context, context->structure_type, description, 0);
}

static void lm_context_init(LmContext *context) {
    const char *names[] = { "type", "Structure", "size_t", "@", "name" };
    size_t sizes[] = { sizeof(Lmx), sizeof(Lmx), sizeof(size_t), sizeof(void *), 0 };
    size_t aligns[] = { LM_ALIGN(Lmx), LM_ALIGN(Lmx), LM_ALIGN(size_t), LM_ALIGN(void *), 1 };
    enum { PRIMARY_COUNT = sizeof sizes / sizeof sizes[0] };
    Lmx *primary[PRIMARY_COUNT], *empty = NULL;
    size_t i, zero = 0, one = 1;
    memset(context, 0, sizeof *context);
    context->canonical = context;
    for (i = 0; i < PRIMARY_COUNT; ++i)
        primary[i] = (Lmx *)lm_record(context, NULL, sizeof(Lmx), LM_ALIGN(Lmx), NULL);
    context->meta = primary[0];
    context->structure_type = primary[1];
    context->size_type = primary[2];
    context->pointer_type = primary[3];
    context->name_type = primary[4];
    for (i = 0; i < PRIMARY_COUNT; ++i)
        memcpy((unsigned char *)primary[i] - sizeof(TypeRef), &context->meta, sizeof(TypeRef));
    context->types = lm_structure(context, context->structure_type, NULL, 1);
    context->type_index = context->types;
    context->types->storage[0] = lm_record(context, context->pointer_type, sizeof empty, LM_ALIGN(void *), &empty);
    context->strings = lm_structure(context, context->structure_type, NULL, 64);
    context->reserves = lm_structure(context, context->structure_type, NULL, 32);
    context->reserve_count = (size_t *)lm_record(context, context->size_type, sizeof zero, LM_ALIGN(size_t), &zero);
    context->string_count = (size_t *)lm_record(context, context->size_type, sizeof zero, LM_ALIGN(size_t), &zero);
    context->type_count = (size_t *)lm_record(context, context->size_type, sizeof zero, LM_ALIGN(size_t), &zero);
    for (i = 0; i < PRIMARY_COUNT; ++i)
        lm_boot_description(context, primary[i], names[i], sizes[i], aligns[i]);
    for (i = 0; i < PRIMARY_COUNT; ++i) {
        Lmx *node = lm_structure(context, context->structure_type, context->type_index, 4);
        node->storage[0] = primary[i];
        node->storage[1] = lm_record(context, context->pointer_type, sizeof empty, LM_ALIGN(void *), &empty);
        node->storage[2] = lm_record(context, context->pointer_type, sizeof empty, LM_ALIGN(void *), &empty);
        node->storage[3] = lm_record(context, context->size_type, sizeof one, LM_ALIGN(size_t), &one);
        lm_type_publish_node(context, node);
    }
    context->names = lm_structure(context, context->structure_type, NULL, 0);
    context->comments = lm_structure(context, context->structure_type, NULL, 0);
    context->native = lm_structure(context, context->structure_type, NULL, 0);
}

#ifdef LMX_CALLBACKS
/* The fork only reads the sealed canonical tables; the child allocates in its own chunks. */
static void lm_context_fork(LmContext *child, LmContext *parent) {
    size_t zero = 0;
    LmContext *owner = parent->canonical;
    memset(child, 0, sizeof *child);
    child->canonical = owner;
    child->root = parent->root;
    child->types = owner->types;
    child->strings = owner->strings;
    child->string_count = owner->string_count;
    child->type_index = owner->type_index;
    child->type_count = owner->type_count;
    child->meta = owner->meta;
    child->structure_type = owner->structure_type;
    child->size_type = owner->size_type;
    child->pointer_type = owner->pointer_type;
    child->name_type = owner->name_type;
    child->native = parent->native;
    child->requirements = parent->requirements;
    child->reserves = lm_structure(child, child->structure_type, NULL, 32);
    child->reserve_count = (size_t *)lm_record(child, child->size_type, sizeof zero, LM_ALIGN(size_t), &zero);
    child->names = lm_structure(child, child->structure_type, NULL, 0);
    child->comments = lm_structure(child, child->structure_type, NULL, 0);
}
#endif

static void lm_context_destroy(LmContext *context) {
    LmCallChunk *call = context->call_first;
    while (call) { LmCallChunk *next = call->next; free(call->payload); free(call); call = next; }
    context->call_first = context->call_current = NULL;
    LmChunk *chunk = context->message.first;
    while (chunk) { LmChunk *next = chunk->next; free(chunk); chunk = next; }
    context->message.first = context->message.last = NULL;
}

/* @lmx-atomic-declarations@ */
#ifdef LMX_CALLBACKS
typedef struct LmxCallback LmxCallback;
typedef void (*LmCallbackInvoke)(LmxCallback *);
typedef void *(*LmxPosixCallback)(void *);
#ifdef _WIN32
typedef DWORD (WINAPI *LmxWin32Callback)(LPVOID);
#endif
/* An activation context as its fork left it: the next entry of a packet starts there. */
typedef struct LmMark { LmChunk *chunk; size_t used; void **reserves; size_t reserve_slots; } LmMark;

struct LmxCallback {
    LmContext context;
    const void *call;      /* the entry of the target, found when the packet is made */
    void *argument;
    void *result;
    int status;
    LmCallbackInvoke invoke;
    LmMark mark;
    int depth;             /* the entries running now; only the thread that runs the packet touches it */
    int entered;
    int threaded;          /* 1 while the packet has an OS thread: set before the thread is created, cleared if its creation fails */
    int thread_done;       /* 1 once the OS thread's entry has run the packet; read without a join, set with an atomic store */
};

static void lm_context_mark(const LmContext *context, LmMark *mark) {
    mark->chunk = context->message.last;
    mark->used = mark->chunk->used;
    mark->reserves = context->reserves->storage;
    mark->reserve_slots = context->reserves->length;
}

/* Everything the context allocated since its mark is gone; its chunks stay and are filled again. */
static void lm_context_rewind(LmContext *context, const LmMark *mark) {
    context->message.last = mark->chunk;
    mark->chunk->used = mark->used;
    context->reserves->storage = mark->reserves;
    context->reserves->length = mark->reserve_slots;
    memset(mark->reserves, 0, mark->reserve_slots * sizeof(void *));
    *context->reserve_count = 0;
    context->names->storage = NULL;
    context->names->length = 0;
'''

_CORE_PART_4 = r'''    context->comments->storage = NULL;
    context->comments->length = 0;
    memset(context->cells, 0, sizeof context->cells);
}

static LmxCallback *lm_callback_create(LmContext *parent, const void *call, void *argument, LmCallbackInvoke invoke) {
    LmxCallback *packet = (LmxCallback *)calloc(1, sizeof *packet);
    if (!packet) lm_fail("native callback packet allocation failed");
    lmx_count_allocation();
    lm_context_fork(&packet->context, parent);
    lm_context_mark(&packet->context, &packet->mark);
    packet->call = call;
    packet->argument = argument;
    packet->invoke = invoke;
    return packet;
}

/* A packet entered again starts from its mark; what its last entry returned stays readable until then. */
static void lm_callback_run(LmxCallback *packet) {
    if (!packet) lm_fail("null native callback packet");
    if (!packet->depth && packet->entered) lm_context_rewind(&packet->context, &packet->mark);
    packet->entered = 1;
    ++packet->depth;
    packet->invoke(packet);
    --packet->depth;
}

/* A carrier is armed before its OS thread is created and disarmed if the creation fails. A packet that is not armed has no OS thread:
 * it is always done, and its release is never refused for a thread. */
static void lmx_callback_arm(LmxCallback *packet) {
    if (!packet) return;
    packet->thread_done = 0;
    packet->threaded = 1;
}

static void lmx_callback_disarm(LmxCallback *packet) {
    if (packet) packet->threaded = 0;
}

/* The thread flag is one int, written and read through the same atomic provider as the other runtime atomics: the GNU libatomic
 * generic ABI where LMX_USE_LIBATOMIC selects it (TinyCC), the GCC builtins elsewhere. The provider's prototypes come from the
 * atomic declarations, which a unit carries before this code when it uses atomics or callbacks. */
#if defined(LMX_USE_LIBATOMIC) && LMX_USE_LIBATOMIC
#define LMX_THREAD_RELEASE 3
#define LMX_THREAD_ACQUIRE 2
#define LMX_THREAD_STORE(place, value, order) __atomic_store(sizeof(int), place, value, order)
#define LMX_THREAD_LOAD(place, result, order) __atomic_load(sizeof(int), place, result, order)
#else
#define LMX_THREAD_RELEASE __ATOMIC_RELEASE
#define LMX_THREAD_ACQUIRE __ATOMIC_ACQUIRE
#define LMX_THREAD_STORE(place, value, order) __atomic_store(place, value, order)
#define LMX_THREAD_LOAD(place, result, order) __atomic_load(place, result, order)
#endif
static void lmx_callback_mark_done(LmxCallback *packet) {
    if (!packet) return;
#ifdef _WIN32
    InterlockedExchange((volatile LONG *)&packet->thread_done, 1);
#else
    int one = 1;
    LMX_THREAD_STORE(&packet->thread_done, &one, LMX_THREAD_RELEASE);
#endif
}

/* 1 when the packet has no OS thread, or its thread has run it: the non-blocking test before a join */
static int lmx_callback_done(LmxCallback *packet) {
    if (!packet || !packet->threaded) return 1;
#ifdef _WIN32
    return (int)InterlockedCompareExchange((volatile LONG *)&packet->thread_done, 0, 0);
#else
    int value = 0;
    LMX_THREAD_LOAD(&packet->thread_done, &value, LMX_THREAD_ACQUIRE);
    return value;
#endif
}

static void *lmx_callback_posix(void *argument) {
    LmxCallback *packet = (LmxCallback *)argument;
    void *result;
    lm_callback_run(packet);
    result = packet->result;
    lmx_callback_mark_done(packet);
    return result;
}

static int lmx_callback_call(LmxCallback *packet) {
    lm_callback_run(packet);
    return packet->status;
}

#ifdef _WIN32
static DWORD WINAPI lmx_callback_win32(LPVOID argument) {
    LmxCallback *packet = (LmxCallback *)argument;
    lm_callback_run(packet);
    lmx_callback_mark_done(packet);
    return (DWORD)packet->status;
}
#endif

static int lmx_callback_status(LmxCallback *packet) {
    return packet->status;
}

static void *lmx_callback_result(LmxCallback *packet) {
    return packet->result;
}

static int lmx_callback_release(LmxCallback *packet) {
    if (!packet) return 0;
    if (!lmx_callback_done(packet)) return 1;
    lm_context_destroy(&packet->context);
    free(packet);
    return 0;
}
#endif

/* the frame a name is read or written in: none when its owner neither runs nor is bound */
typedef struct LmLazyActivation {
    LmActivation base;
    LmActivation *materialized;
    LmActivation *(*prepare)(LmContext *, void *);
    void (*seed)(LmContext *, LmActivation *, LmActivation *, LmActivation *const *, unsigned);
    unsigned depth;
    void *frame_storage;
    LmActivation **outer;
} LmLazyActivation;

static LmActivation *lm_lazy_activation(LmContext *context, LmLazyActivation *local,
                                         void *frame_storage, LmActivation **local_outer,
                                         const Lmx *owner, LmActivation *(*prepare)(LmContext *, void *),
                                         void (*seed)(LmContext *, LmActivation *, LmActivation *, LmActivation *const *, unsigned),
                                         LmActivation *const *outer, unsigned depth) {
    size_t bytes;
    if ((size_t)depth > (SIZE_MAX - sizeof(LmLazyActivation)) / sizeof(LmActivation *))
        lm_fail("lexical activation size overflow");
    bytes = sizeof(LmLazyActivation) + (size_t)depth * sizeof(LmActivation *);
    LmLazyActivation *lazy = local ? local : (LmLazyActivation *)lm_backing(context, bytes, LM_ALIGN(LmLazyActivation), NULL);
    memset(lazy, 0, sizeof *lazy);
    lazy->outer = local ? local_outer : (LmActivation **)(lazy + 1);
    lazy->frame_storage = frame_storage;
    lazy->base.owner = owner;
    lazy->base.lazy = 1;
    lazy->prepare = prepare;
    lazy->seed = seed;
    lazy->depth = depth;
    if (depth) memcpy(lazy->outer, outer, (size_t)depth * sizeof(LmActivation *));
    return &lazy->base;
}

static LmActivation *lm_data(LmContext *context, LmActivation *frame) {
    if (!frame) lm_fail("inactive lexical DATA");
    if (frame->lazy) {
        LmLazyActivation *lazy = (LmLazyActivation *)frame;
        if (!lazy->materialized) {
            lazy->materialized = lazy->prepare(context, lazy->frame_storage);
            lazy->seed(context, lazy->materialized, NULL, lazy->outer, lazy->depth);
        }
        return lazy->materialized;
    }
    return frame;
}

/* the frame of `owner` among the caller's lexical ones, at its depth, else the owner's running frame */
static LmActivation *lm_outer(LmContext *context, LmActivation *const *outer, unsigned depth, unsigned at,
                              const Lmx *owner, unsigned cell) {
    if (at < depth && outer[at] && outer[at]->owner == owner) return outer[at];
    return context->cells[cell];
}

static Lmx *lm_array(LmContext *context, TypeRef type, Lmx *parent, size_t count,
                     size_t item_size, size_t alignment, const void *values, int dynamic) {
    Lmx value;
    Lmx *array;
    size_t capacity = count, rank = *(size_t *)type->storage[4], i, known = 1;
    Lmx *dimensions = (Lmx *)type->storage[5];
    value.parent = parent;
    value.length = count;
    if (dynamic) {
        for (i = 0; i < rank; ++i) {
            size_t extent = *(size_t *)dimensions->storage[i];
            if (extent != SIZE_MAX) {
                if (extent && known > SIZE_MAX / extent) lm_fail("Array known-axis product overflow");
                known *= extent;
            }
        }
        if (capacity < known) capacity = known;
    }
    if (item_size && capacity > SIZE_MAX / item_size) lm_fail("array size overflow");
    value.storage = capacity ? (void **)lm_backing(context,
                                                  capacity * item_size, alignment, NULL) : NULL;
    if (count && values) memcpy(value.storage, values, count * item_size);
    array = (Lmx *)lm_record(context, type, sizeof value, LM_ALIGN(Lmx), &value);
    if (dynamic) {
        *lm_reserve_slot(context, array, capacity) = capacity;
    }
    return array;
}

static size_t lm_array_dimension(LmContext *context, const Lmx *array, size_t axis) {
    TypeRef type;
    const Lmx *dimensions;
    size_t rank, i, unknown = 0, known = 1, requested;
    (void)context;
    memcpy(&type, (const unsigned char *)array - sizeof(TypeRef), sizeof type);
    rank = *(size_t *)type->storage[4];
    dimensions = (const Lmx *)type->storage[5];
    if (axis >= rank) lm_fail("Array coordinate axis is outside its TYPE rank");
    requested = *(size_t *)dimensions->storage[axis];
    if (requested != SIZE_MAX) return requested;
    for (i = 0; i < rank; ++i) {
        size_t extent = *(size_t *)dimensions->storage[i];
        if (extent == SIZE_MAX) ++unknown;
        else {
            if (extent && known > SIZE_MAX / extent) lm_fail("Array known-axis product overflow");
            known *= extent;
        }
    }
    if (unknown != 1 || !known || array->length % known)
        lm_fail("Array dimension cannot be inferred from TYPE and length");
    return array->length / known;
}

static void lm_array_copy(Lmx *destination, const Lmx *source, size_t item_size) {
    if (destination->length != source->length) lm_fail("array assignment changes extent");
    if (destination->length) memmove(destination->storage, source->storage, destination->length * item_size);
}

/* Source annotations are ordinary records in this Message, as are names.
   The anchor is an owner plus its actual field index, never a second source
   tree. SIZE_MAX denotes a document annotation anchored to the source root.
   Placement: 0 before the occurrence, 1 within its written form, 2 after it.
   Coordinates retain original positioning; a printer may reflow comments with
   their occurrence. Only comment bytes are retained, not an archive of code. */
static void lm_comment(LmContext *context, Lmx *owner, size_t index, size_t placement,
                        const char *source, size_t offset, size_t line, size_t column,
                        const char *text, size_t length, size_t ordinal) {
    Lmx *row = lm_structure(context, context->structure_type, context->comments, 9);
    TypeRef character = lm_type(context, "char", sizeof(char), LM_ALIGN(char));
    TypeRef text_type = lm_array_type(context, character, 1, &length);
    row->storage[0] = lm_record(context, context->pointer_type, sizeof owner, LM_ALIGN(void *), &owner);
    row->storage[1] = lm_record(context, context->size_type, sizeof index, LM_ALIGN(size_t), &index);
    row->storage[2] = lm_record(context, context->size_type, sizeof placement, LM_ALIGN(size_t), &placement);
    row->storage[3] = lm_intern(context, source);
    row->storage[4] = lm_record(context, context->size_type, sizeof offset, LM_ALIGN(size_t), &offset);
    row->storage[5] = lm_record(context, context->size_type, sizeof line, LM_ALIGN(size_t), &line);
    row->storage[6] = lm_record(context, context->size_type, sizeof column, LM_ALIGN(size_t), &column);
    row->storage[7] = lm_array(context, text_type, row, length, sizeof(char), LM_ALIGN(char), text, 0);
    row->storage[8] = lm_record(context, context->size_type, sizeof ordinal, LM_ALIGN(size_t), &ordinal);
    lm_append(context, context->comments, row);
}
'''

ATOMIC_PLACEHOLDER = "/* @lmx-atomic-declarations@ */\n"
_CORE_BASE = _CORE_PART_0 + _CORE_PART_1 + _CORE_PART_2 + _CORE_PART_3 + _CORE_PART_4
CORE_PRELUDE = _CORE_BASE.replace(ATOMIC_PLACEHOLDER, "")
# Compatibility import for old component checks: there is only one name table.
STRUCTURAL_NAME_CORE_PRELUDE = CORE_PRELUDE


def core_prelude(has_square_names: bool = False, atomics: bool = False) -> str:
    """One representation, independent of the spelling of a declared TYPE; a unit that uses atomics or callbacks gets the
    atomic declarations at the placeholder, before the first use."""
    return CORE_PRELUDE_WITH_ATOMICS if atomics else CORE_PRELUDE


ATOMIC_DECLARATIONS = r"""
/* LMX atomic operations used by this translation unit. */
#if defined(LMX_USE_LIBATOMIC) && LMX_USE_LIBATOMIC
/* GNU libatomic generic ABI, with an explicit object size and typed buffers. */
extern void __atomic_load(size_t, const volatile void *, void *, int);
extern void __atomic_store(size_t, volatile void *, void *, int);
extern void __atomic_exchange(size_t, volatile void *, void *, void *, int);
#define LMX_ATOMIC_RELAXED 0
#define LMX_ATOMIC_ACQUIRE 2
#define LMX_ATOMIC_RELEASE 3
#define LMX_ATOMIC_LOAD(size, place, result, order) __atomic_load(size, place, result, order)
#define LMX_ATOMIC_STORE(size, place, value, order) __atomic_store(size, place, value, order)
#define LMX_ATOMIC_EXCHANGE(size, place, value, result, order) __atomic_exchange(size, place, value, result, order)
#else
#define LMX_ATOMIC_RELAXED __ATOMIC_RELAXED
#define LMX_ATOMIC_ACQUIRE __ATOMIC_ACQUIRE
#define LMX_ATOMIC_RELEASE __ATOMIC_RELEASE
#define LMX_ATOMIC_LOAD(size, place, result, order) __atomic_load(place, result, order)
#define LMX_ATOMIC_STORE(size, place, value, order) __atomic_store(place, value, order)
#define LMX_ATOMIC_EXCHANGE(size, place, value, result, order) __atomic_exchange(place, value, result, order)
#endif
"""


CORE_PRELUDE_WITH_ATOMICS = _CORE_BASE.replace(ATOMIC_PLACEHOLDER, ATOMIC_DECLARATIONS)


def thread_local_declarations(fields: list[tuple[str, str]]) -> str:
    """Emit one set of typed places for LMX TLS declarations and runtime counters."""
    fields = [
        ("size_t", "lm_allocation_count"),
        ("size_t", "lm_growth_count"),
        ("size_t", "lm_search_count"),
        ("size_t", "lm_name_row_count"),
        *fields,
    ]
    members = "\n".join(f"    {ctype} {name};" for ctype, name in fields)
    native = "\n".join(f"static LMX_THREAD_LOCAL {ctype} {name} = 0;" for ctype, name in fields)
    return r'''
#if defined(LMX_USE_PTHREAD_TLS) && LMX_USE_PTHREAD_TLS
#include <pthread.h>

typedef struct LmThreadState {
''' + members + r'''
} LmThreadState;

static pthread_once_t lm_tls_once = PTHREAD_ONCE_INIT;
static pthread_key_t lm_tls_key;
static int lm_tls_key_status;

static void lm_tls_create_key(void) {
    lm_tls_key_status = pthread_key_create(&lm_tls_key, free);
}

static LmThreadState *lm_tls_state(void) {
    LmThreadState *state;
    if (pthread_once(&lm_tls_once, lm_tls_create_key) != 0 || lm_tls_key_status != 0)
        lm_fail("POSIX TLS key creation failed");
    state = pthread_getspecific(lm_tls_key);
    if (!state) {
        state = malloc(sizeof *state);
        if (!state) lm_fail("POSIX TLS allocation failed");
        *state = (LmThreadState){0};
        if (pthread_setspecific(lm_tls_key, state) != 0) {
            free(state);
            lm_fail("POSIX TLS attachment failed");
        }
    }
    return state;
}

static void lm_release_thread_storage(void) {
    LmThreadState *state;
    if (pthread_once(&lm_tls_once, lm_tls_create_key) != 0 || lm_tls_key_status != 0)
        return;
    state = pthread_getspecific(lm_tls_key);
    if (state) {
        if (pthread_setspecific(lm_tls_key, NULL) != 0)
            lm_fail("POSIX TLS release failed");
        free(state);
    }
}

#define LMX_TLS_PLACE(name) (lm_tls_state()->name)
#else
#ifdef _MSC_VER
#define LMX_THREAD_LOCAL __declspec(thread)
#else
#define LMX_THREAD_LOCAL __thread
#endif
''' + native + r'''

static void lm_release_thread_storage(void) {}
#define LMX_TLS_PLACE(name) (name)
#endif

static size_t lmx_allocations(void) { return LMX_TLS_PLACE(lm_allocation_count); }
static void lmx_count_allocation(void) { ++LMX_TLS_PLACE(lm_allocation_count); }
static size_t lmx_growth(void) { return LMX_TLS_PLACE(lm_growth_count); }
static void lmx_count_growth(void) { ++LMX_TLS_PLACE(lm_growth_count); }
static size_t lmx_searches(void) { return LMX_TLS_PLACE(lm_search_count); }
static void lmx_count_search(void) { ++LMX_TLS_PLACE(lm_search_count); }
static size_t lmx_name_rows(void) { return LMX_TLS_PLACE(lm_name_row_count); }
static void lmx_count_name_row(void) { ++LMX_TLS_PLACE(lm_name_row_count); }
'''


PRELUDE = CORE_PRELUDE + thread_local_declarations([])
