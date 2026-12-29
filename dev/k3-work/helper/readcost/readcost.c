/* readcost.c (helper, 29 December 2026; speed's READ-COST-72, condition 4 of fable_pc's list).
 * One read per loop iteration; the variant is chosen with -DVARIANT=n:
 *   0  baseline: the loop, the barrier and the sink update only; every other variant is reported minus this;
 *   1  (a) today's climb, the bodies of lmx.c: two above_up steps (l_Records_owner_above_to_ref_up, lmx.c:15034)
 *      and two index_read steps (l_Records_owner_index_to_ref_read, lmx.c:15023), with their null checks;
 *   2  (b) a plain file-scope base pointer and an offset;
 *   3  (c) a __thread base pointer and an offset (gcc only: TinyCC 0.9.27 rejects __thread, tls_test.sh);
 *   4  (d) Thread\ref_lmx\current() as the 232 kernel has it: l_Thread_ref_lmx_current (lmx.c:15868) reads the
 *      thread-state block through l_Platform_tls_block_current (lmx.c:20331), which calls pthread_getspecific;
 *      the current Thread is then its field lmx_thread_current (LMX_TLS_PLACE, lmx.c:3560); the Thread's storage is
 *      the arena, whose base table gives the read: thread -> arena -> base -> an offset.
 * The loop count comes from argv[1]. The sink is printed, so no read is removed.
 * Every iteration loads the value its read starts from (the climb's start node, the base pointer, the thread):
 * BARRIER keeps the compiler from holding it in a register across iterations.
 */
#include <pthread.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#ifndef VARIANT
#define VARIANT 0
#endif

typedef struct KernelLmx KernelLmx;
struct KernelLmx {
    KernelLmx *parent;
    size_t length;
    void *storage;
};

typedef struct Arena {
    void **base;
} Arena;

typedef struct LmThreadState {
    KernelLmx *lmx_thread_current;
} LmThreadState;

static volatile uintptr_t sink;

/* (a) the two steps of lmx.c, with the same null checks */
static KernelLmx *above_up(KernelLmx *owner)
{
    if (owner == 0) {
        return 0;
    }
    return owner->parent;
}

static void *index_read(KernelLmx *owner, size_t index)
{
    void **fields;
    if (owner == 0) {
        return 0;
    }
    fields = (void **)(owner->storage);
    return fields[index];
}

/* the tree of (a): root -> 4 children -> 4 grandchildren each; the climb starts at a grandchild */
static KernelLmx root_node;
static KernelLmx child_node[4];
static KernelLmx grand_node[4][4];
static KernelLmx *root_storage[4];
static void *child_storage[4][4];
static KernelLmx *start_node;

/* (b): a plain file-scope base pointer */
static void *plain_table[16];
static void **plain_base;

/* (c): a __thread base pointer; not compiled under TinyCC (see the #error) */
#if VARIANT == 3
#if defined(__TINYC__)
#error "TinyCC 0.9.27 rejects __thread (tls_test.sh): there is no variant 3 under TinyCC"
#endif
static __thread void **tls_base;
#endif

/* (d): the thread-state block (its address is set for the main thread under the key) and the Thread whose storage is an arena */
static pthread_key_t tls_key;
static LmThreadState tls_state;
static KernelLmx thread_node;
static Arena thread_arena;
static void *arena_table[16];

static LmThreadState *tls_block_current(void)
{
    LmThreadState *block = (LmThreadState *)pthread_getspecific(tls_key);
    if (block == 0) {
        abort();
    }
    return block;
}

static KernelLmx *thread_ref_lmx_current(void)
{
    return (KernelLmx *)(tls_block_current()->lmx_thread_current);
}

#ifdef __TINYC__
static void barrier_call(void)
{
}
#define BARRIER() barrier_call()
#else
#define BARRIER() __asm__ volatile("" ::: "memory")
#endif

static void setup(void)
{
    size_t i;
    size_t j;
    for (i = 0; i < 4; i++) {
        child_node[i].parent = &root_node;
        root_storage[i] = &child_node[i];
        for (j = 0; j < 4; j++) {
            grand_node[i][j].parent = &child_node[i];
            child_storage[i][j] = &grand_node[i][j];
        }
        child_node[i].storage = child_storage[i];
    }
    root_node.parent = 0;
    root_node.storage = root_storage;
    start_node = &grand_node[0][0];
    for (i = 0; i < 16; i++) {
        plain_table[i] = &plain_table[(i + 1) & 15];
        arena_table[i] = &arena_table[(i + 1) & 15];
    }
    plain_base = plain_table;
#if VARIANT == 3
    tls_base = arena_table;
#endif
    thread_node.storage = &thread_arena;
    thread_arena.base = arena_table;
    tls_state.lmx_thread_current = &thread_node;
    if (pthread_key_create(&tls_key, 0) != 0 || pthread_setspecific(tls_key, &tls_state) != 0) {
        abort();
    }
}

#if VARIANT == 0
#define READ_ONE(k) do { sink ^= (uintptr_t)(k); } while (0)
#elif VARIANT == 1
#define READ_ONE(k) do { \
        KernelLmx *x = start_node; \
        KernelLmx *p = above_up(above_up(x)); \
        KernelLmx *y = (KernelLmx *)index_read(p, (size_t)((k) & 3)); \
        void *z = index_read(y, (size_t)(((k) >> 2) & 3)); \
        sink ^= (uintptr_t)z; \
    } while (0)
#elif VARIANT == 2
#define READ_ONE(k) do { \
        void *v = plain_base[(k) & 15]; \
        sink ^= (uintptr_t)v; \
    } while (0)
#elif VARIANT == 3
#define READ_ONE(k) do { \
        void *v = tls_base[(k) & 15]; \
        sink ^= (uintptr_t)v; \
    } while (0)
#elif VARIANT == 4
#define READ_ONE(k) do { \
        KernelLmx *t = thread_ref_lmx_current(); \
        Arena *a = (Arena *)(t->storage); \
        void *v = a->base[(k) & 15]; \
        sink ^= (uintptr_t)v; \
    } while (0)
#else
#error "VARIANT must be 0 to 4"
#endif

int main(int argc, char **argv)
{
    long n = (argc > 1) ? atol(argv[1]) : 1000000L;
    long k;
    setup();
    for (k = 0; k < n; k++) {
        BARRIER();
        READ_ONE(k);
    }
    printf("variant %d n %ld sink %lu\n", VARIANT, n, (unsigned long)sink);
    return 0;
}
