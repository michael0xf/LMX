/* the three walks of list.c (bump, sum, reverse; 1000 nodes shuffled, 200000 rounds) over five layouts of a node. SHAPE = 0..4 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct H { struct H *parent; size_t length; void *storage; } H;
#if SHAPE == 0 || SHAPE == 4          /* C: a struct; 4: the same padded to 80 bytes */
typedef struct N { int value; struct N *next;
#if SHAPE == 4
    char pad[64];
#endif
} N;
typedef N *P;
#define VALUE(p) ((p)->value)
#define NEXT(p) ((p)->next)
#else                                  /* 1: ours, TYPE word before header and cells, table of pointers; 2: no TYPE words; 3: the values in the table's slots */
typedef H *P;
#if SHAPE == 3
#define VALUE(p) (*(int *) &((void **) (p)->storage)[0])
#define NEXT(p) (*(P *) &((void **) (p)->storage)[1])
#else
#define VALUE(p) (*(int *) ((void **) (p)->storage)[0])
#define NEXT(p) (*(P *) ((void **) (p)->storage)[1])
#endif
#endif
static unsigned char *at;
static void *take(size_t n) { void *r = at; at += (n + 7) & ~(size_t) 7; return r; }
static P make(void) {
#if SHAPE == 0 || SHAPE == 4
    return take(sizeof(N));
#else
    H *h; void **t;
#if SHAPE == 1
    take(8);
#endif
    h = take(sizeof(H)); t = take(16); h->storage = t; h->length = 2;
#if SHAPE == 1
    take(8); t[0] = take(8); take(8); t[1] = take(8);
#elif SHAPE == 2
    t[0] = take(8); t[1] = take(8);
#endif
    return h;
#endif
}
int main(void) {
    static P nodes[1000]; static int order[1000]; unsigned seed = 1; long sum = 0; int i, round;
    at = aligned_alloc(64, 1 << 20); memset(at, 0, 1 << 20);
    for (i = 0; i < 1000; i++) nodes[i] = make();
    for (i = 0; i < 1000; i++) order[i] = i;
    for (i = 999; i > 0; i--) { seed = seed * 1103515245U + 12345U; int j = (seed >> 8) % (i + 1), t = order[i]; order[i] = order[j]; order[j] = t; }
    for (i = 0; i < 999; i++) { P p = nodes[order[i]]; VALUE(p) = order[i]; NEXT(p) = nodes[order[i + 1]]; }
    VALUE(nodes[order[999]]) = order[999];
    P head = nodes[order[0]];
    for (round = 0; round < 200000; round++) {
        P c; for (c = head; c; c = NEXT(c)) VALUE(c) = VALUE(c) + round % 3;
        for (c = head; c; c = NEXT(c)) sum += VALUE(c);
        P prev = 0, cur = head; while (cur) { P nx = NEXT(cur); NEXT(cur) = prev; prev = cur; cur = nx; } head = prev;
    }
    printf("%ld\n", sum); return 0;
}
