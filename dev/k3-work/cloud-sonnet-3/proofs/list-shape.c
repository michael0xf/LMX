/* list-shape.c (cloud-sonnet-3): gcc -O2 list-shape.c; list.c with each node laid as the instance of kernel 222 lies in the arena (read in gdb): a header of 24 bytes whose
   third word is the address of a table, the table behind it, the cell of each field apart from the node's start, 528 bytes
   a node; a field is read by header -> table -> cell */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct node { void *head[2]; void **storage; } node;
#define VALUE(n) (*(int *)((n)->storage[0]))
#define NEXT(n) (*(node **)((n)->storage[1]))

static node *make(char *at)
{
    node *n = (node *)at;
    n->storage = (void **)(at + 24);
    n->storage[0] = at + 48;
    n->storage[1] = at + 152;
    return n;
}

static long sum_list(node *head)
{
    long s = 0;
    for (node *c = head; c != 0; c = NEXT(c))
        s += (long)VALUE(c);
    return s;
}

static void bump(node *head, int by)
{
    for (node *c = head; c != 0; c = NEXT(c))
        VALUE(c) = VALUE(c) + by;
}

int main(void)
{
    char *arena = calloc(1000, 528);
    static node *nodes[1000];
    static int order[1000];
    for (size_t i = 0; i < 1000; i++)
        nodes[i] = make(arena + 528 * i);
    for (size_t i = 0; i < 1000; i++)
        order[i] = (int)i;
    uint32_t seed = 1U;
    for (size_t i = 999; i > 0; i--) {
        seed = seed * 1103515245U + 12345U;
        size_t j = (size_t)(seed >> 8) % (i + 1);
        int t = order[i];
        order[i] = order[j];
        order[j] = t;
    }
    for (size_t i = 0; i < 999; i++) {
        node *p = nodes[order[i]];
        VALUE(p) = order[i];
        NEXT(p) = nodes[order[i + 1]];
    }
    VALUE(nodes[order[999]]) = order[999];
    node *head = nodes[order[0]];
    long sum = 0;
    for (int round = 0; round < 200000; round++) {
        bump(head, round % 3);
        sum += sum_list(head);
        node *prev = 0, *cur = head;
        while (cur != 0) {
            node *nx = NEXT(cur);
            NEXT(cur) = prev;
            prev = cur;
            cur = nx;
        }
        head = prev;
    }
    printf("%ld\n", sum);
    return 0;
}
