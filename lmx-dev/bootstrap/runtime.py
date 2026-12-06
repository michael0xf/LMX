"""C99 lowering support emitted into the standalone translation unit.

There is no evaluator or bytecode here. Native methods emitted by compiler.py
operate on C locals and on the single source graph. The graph's records share
one source graph; native callback activations own separate allocation arenas.
"""

PRELUDE = r'''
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

#ifdef LMX_CALLBACKS
#ifdef _WIN32
#include <windows.h>
typedef CRITICAL_SECTION LmGate;
#else
#include <pthread.h>
typedef pthread_mutex_t LmGate;
#endif
#else
typedef int LmGate;
#endif

typedef struct Lmx Lmx;
typedef const Lmx *TypeRef;
struct Lmx { Lmx *parent; size_t length; void **storage; };
typedef union LmAlignment { long double ld; void *p; long long n; } LmAlignment;
typedef struct LmChunk {
    struct LmChunk *next;
    size_t used;
    size_t capacity;
    LmAlignment alignment;
    unsigned char bytes[];
} LmChunk;
typedef struct LmMessage { LmChunk *first; LmChunk *last; } LmMessage;
typedef struct LmActivation {
    const Lmx *owner;
    struct LmActivation *previous;
} LmActivation;
typedef struct LmBinding {
    const Lmx *owner;
    LmActivation *frame;
    struct LmBinding *previous;
} LmBinding;
typedef struct LmContext {
    LmMessage message;
    struct LmContext *canonical;
    LmGate gate;
    size_t borrowers;
    Lmx *root;
    Lmx *types;
    Lmx *names;
    Lmx *comments;
    Lmx *native;
    Lmx *requirements;
    Lmx *reserves;
    Lmx *strings;
    Lmx *type_index;
    size_t *reserve_count;
    size_t *string_count;
    size_t *type_count;
    LmActivation *active;
    LmBinding *bindings;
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

static void lm_gate_init(LmContext *context) {
#ifdef LMX_CALLBACKS
#ifdef _WIN32
    InitializeCriticalSection(&context->gate);
#else
    pthread_mutexattr_t attributes;
    if (pthread_mutexattr_init(&attributes) ||
        pthread_mutexattr_settype(&attributes, PTHREAD_MUTEX_RECURSIVE) ||
        pthread_mutex_init(&context->gate, &attributes)) lm_fail("canonical mutex initialization failed");
    pthread_mutexattr_destroy(&attributes);
#endif
#else
    (void)context;
#endif
}

static void lm_gate_enter(LmContext *context) {
#ifdef LMX_CALLBACKS
#ifdef _WIN32
    EnterCriticalSection(&context->canonical->gate);
#else
    if (pthread_mutex_lock(&context->canonical->gate)) lm_fail("canonical mutex lock failed");
#endif
#else
    (void)context;
#endif
}

static void lm_gate_leave(LmContext *context) {
#ifdef LMX_CALLBACKS
#ifdef _WIN32
    LeaveCriticalSection(&context->canonical->gate);
#else
    if (pthread_mutex_unlock(&context->canonical->gate)) lm_fail("canonical mutex unlock failed");
#endif
#else
    (void)context;
#endif
}

static void lm_gate_destroy(LmContext *context) {
#ifdef LMX_CALLBACKS
#ifdef _WIN32
    DeleteCriticalSection(&context->gate);
#else
    if (pthread_mutex_destroy(&context->gate)) lm_fail("canonical mutex destruction failed");
#endif
#else
    (void)context;
#endif
}

static void *lm_allocate_bytes(LmContext *context, size_t bytes, size_t alignment, size_t prefix) {
    LmChunk *chunk;
    size_t offset, capacity;
    uintptr_t start;
    void *result;
    lm_gate_enter(context);
    chunk = context->message.last;
    if (alignment < sizeof(TypeRef) && prefix) alignment = sizeof(TypeRef);
    if (!alignment || bytes > SIZE_MAX - alignment - prefix) lm_fail("record size overflow");
    if (chunk) {
        start = (uintptr_t)(chunk->bytes + chunk->used + prefix);
        offset = chunk->used + prefix + (alignment - start % alignment) % alignment;
    } else offset = 0;
    if (!chunk || offset > chunk->capacity || bytes > chunk->capacity - offset) {
        capacity = bytes + alignment + prefix;
        if (capacity < 65536) capacity = 65536;
        if (capacity > SIZE_MAX - offsetof(LmChunk, bytes)) lm_fail("arena size overflow");
        chunk = (LmChunk *)malloc(offsetof(LmChunk, bytes) + capacity);
        if (!chunk) lm_fail("out of memory");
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
    result = chunk->bytes + offset;
    lm_gate_leave(context);
    return result;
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

static char *lm_intern_owned(LmContext *context, const char *text) {
    Lmx *table = context->strings;
    size_t index, i, capacity;
    void **slots;
    index = lm_hash_text(text) % table->length;
    while (table->storage[index]) {
        if (strcmp((char *)table->storage[index], text) == 0)
            return (char *)table->storage[index];
        index = (index + 1) % table->length;
    }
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

static char *lm_intern(LmContext *context, const char *text) {
    char *result;
    context = context->canonical;
    lm_gate_enter(context);
    result = lm_intern_owned(context, text);
    lm_gate_leave(context);
    return result;
}

static size_t *lm_reserve_slot_owned(LmContext *context, Lmx *owner, size_t initial) {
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

static size_t *lm_reserve_slot(LmContext *context, Lmx *owner, size_t initial) {
    size_t *result;
    lm_gate_enter(context);
    result = lm_reserve_slot_owned(context, owner, initial);
    lm_gate_leave(context);
    return result;
}

static void lm_append_owned(LmContext *context, Lmx *list, void *value) {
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

static void lm_append(LmContext *context, Lmx *list, void *value) {
    lm_gate_enter(context);
    lm_append_owned(context, list, value);
    lm_gate_leave(context);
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

static TypeRef lm_type_full_owned(LmContext *context, const char *name, size_t size, size_t alignment,
                            TypeRef target, size_t rank, const size_t *shape) {
    Lmx *node = *(Lmx **)context->type_index->storage[0];
    Lmx *description, *dimensions, *empty = NULL;
    size_t i, height = 1;
    while (node) {
        int comparison;
        description = (Lmx *)node->storage[0];
        comparison = lm_type_compare(description, name, size, alignment, target, rank, shape);
        if (!comparison) return description;
        node = lm_type_child(node, comparison > 0 ? 1 : 2);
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

static TypeRef lm_type_full(LmContext *context, const char *name, size_t size, size_t alignment,
                            TypeRef target, size_t rank, const size_t *shape) {
    TypeRef result;
    context = context->canonical;
    lm_gate_enter(context);
    result = lm_type_full_owned(context, name, size, alignment, target, rank, shape);
    lm_gate_leave(context);
    return result;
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

static void lm_name(LmContext *context, void **slot, const char *name) {
    Lmx *row;
    char *canonical = lm_intern(context, name);
    row = lm_structure(context, context->structure_type, context->names, 2);
    row->storage[0] = lm_record(context, context->pointer_type, sizeof slot, LM_ALIGN(void *), &slot);
    row->storage[1] = canonical;
    lm_append(context, context->names, row);
}

static void lm_boot_description(LmContext *context, Lmx *description, const char *name,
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
    lm_gate_init(context);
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
static void lm_context_fork(LmContext *child, LmContext *parent) {
    size_t zero = 0;
    LmContext *owner = parent->canonical;
    lm_gate_enter(owner);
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
    ++owner->borrowers;
    lm_gate_leave(owner);
}
#endif

static void lm_context_destroy(LmContext *context) {
    LmContext *owner = context->canonical;
    LmChunk *chunk;
    lm_gate_enter(owner);
    if (context == owner && owner->borrowers) lm_fail("source owner still has native callback borrowers");
    chunk = context->message.first;
    while (chunk) { LmChunk *next = chunk->next; free(chunk); chunk = next; }
    context->message.first = context->message.last = NULL;
    if (context != owner) --owner->borrowers;
    lm_gate_leave(owner);
    if (context == owner) lm_gate_destroy(owner);
}

#ifdef LMX_CALLBACKS
typedef struct LmxCallback LmxCallback;
typedef void (*LmCallbackInvoke)(LmxCallback *);
typedef void *(*LmxPosixCallback)(void *);
#ifdef _WIN32
typedef DWORD (WINAPI *LmxWin32Callback)(LPVOID);
#endif
struct LmxCallback {
    LmContext context;
    Lmx *target;
    void *argument;
    void *result;
    int status;
    int state;
    LmCallbackInvoke invoke;
};

static LmxCallback *lm_callback_create(LmContext *parent, Lmx *target, void *argument, LmCallbackInvoke invoke) {
    LmxCallback *packet = (LmxCallback *)calloc(1, sizeof *packet);
    if (!packet) lm_fail("native callback packet allocation failed");
    lm_context_fork(&packet->context, parent);
    packet->target = target;
    packet->argument = argument;
    packet->invoke = invoke;
    return packet;
}

static void lm_callback_run(LmxCallback *packet) {
    if (!packet) lm_fail("null native callback packet");
    lm_gate_enter(&packet->context);
    if (packet->state) lm_fail("native callback packet is single use");
    packet->state = 1;
    lm_gate_leave(&packet->context);
    packet->invoke(packet);
    lm_gate_enter(&packet->context);
    packet->state = 2;
    lm_gate_leave(&packet->context);
}

static void *lmx_callback_posix(void *argument) {
    LmxCallback *packet = (LmxCallback *)argument;
    void *result;
    lm_callback_run(packet);
    result = packet->result;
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
    return (DWORD)packet->status;
}
#endif

static int lmx_callback_status(LmxCallback *packet) {
    if (packet->state != 2) lm_fail("native callback status requires completion and join");
    return packet->status;
}

static void *lmx_callback_result(LmxCallback *packet) {
    if (packet->state != 2) lm_fail("native callback result requires completion and join");
    return packet->result;
}

static void lmx_callback_release(LmxCallback *packet) {
    if (!packet) return;
    if (packet->state == 1) lm_fail("native callback release requires completion and join");
    lm_context_destroy(&packet->context);
    free(packet);
}
#endif

static LmActivation *lm_find(LmContext *context, const Lmx *owner) {
    LmActivation *frame;
    for (frame = context->active; frame; frame = frame->previous)
        if (frame->owner == owner) return frame;
    return NULL;
}

static LmActivation *lm_bound(LmContext *context, const Lmx *owner) {
    LmBinding *binding;
    for (binding = context->bindings; binding; binding = binding->previous)
        if (binding->owner == owner) return binding->frame;
    return NULL;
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
