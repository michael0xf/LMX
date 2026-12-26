/* bintree-shape.c (cloud-sonnet-3): gcc -O2 bintree-shape.c; bintree.c with each node laid as the instance of kernel 222 lies in the arena (read in gdb): header, table of three
   addresses, the cells at +56, +160, +264, 528 bytes a node */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct node { void *head[2]; void **storage; } node;
#define KEY(n) (*(int *)((n)->storage[0]))
#define LEFT(n) (*(node **)((n)->storage[1]))
#define RIGHT(n) (*(node **)((n)->storage[2]))

static node *make(char *at)
{
    node *n = (node *)at;
    n->storage = (void **)(at + 24);
    n->storage[0] = at + 56;
    n->storage[1] = at + 160;
    n->storage[2] = at + 264;
    return n;
}

static void insert(node *root, node *n)
{
    node *c = root;
    while (c != 0) {
        if (KEY(n) < KEY(c)) {
            if (LEFT(c) == 0) {
                LEFT(c) = n;
                return;
            }
            c = LEFT(c);
        } else {
            if (RIGHT(c) == 0) {
                RIGHT(c) = n;
                return;
            }
            c = RIGHT(c);
        }
    }
}

static int depth(node *root, int key)
{
    node *c = root;
    int d = 0;
    while (c != 0) {
        d++;
        if (KEY(c) == key)
            return d;
        if (key < KEY(c))
            c = LEFT(c);
        else
            c = RIGHT(c);
    }
    return 0 - d;
}

int main(void)
{
    char *arena = calloc(20000, 528);
    static node *nodes[20000];
    for (size_t i = 0; i < 20000; i++)
        nodes[i] = make(arena + 528 * i);
    uint32_t seed = 1U;
    for (size_t i = 0; i < 20000; i++) {
        seed = seed * 1103515245U + 12345U;
        KEY(nodes[i]) = (int)((seed >> 8) % 100000U);
    }
    node *root = nodes[0];
    for (size_t i = 1; i < 20000; i++)
        insert(root, nodes[i]);
    long sum = 0;
    for (size_t i = 0; i < 14000000; i++) {
        seed = seed * 1103515245U + 12345U;
        sum += (long)depth(root, (int)((seed >> 8) % 100000U));
    }
    printf("%ld\n", sum);
    return 0;
}
