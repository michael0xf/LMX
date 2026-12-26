/* bintree.c (cloud-sonnet-3): the pair of bintree.lm2 */
#include <stdint.h>
#include <stdio.h>

typedef struct node { int key; struct node *left, *right; } node;

static void insert(node *root, node *n)
{
    node *c = root;
    while (c != 0) {
        if (n->key < c->key) {
            if (c->left == 0) {
                c->left = n;
                return;
            }
            c = c->left;
        } else {
            if (c->right == 0) {
                c->right = n;
                return;
            }
            c = c->right;
        }
    }
}

static int depth(const node *root, int key)
{
    const node *c = root;
    int d = 0;
    while (c != 0) {
        d++;
        if (c->key == key)
            return d;
        if (key < c->key)
            c = c->left;
        else
            c = c->right;
    }
    return 0 - d;
}

int main(void)
{
    static node nodes[20000];
    uint32_t seed = 1U;
    for (size_t i = 0; i < 20000; i++) {
        seed = seed * 1103515245U + 12345U;
        nodes[i].key = (int)((seed >> 8) % 100000U);
    }
    node *root = &nodes[0];
    for (size_t i = 1; i < 20000; i++)
        insert(root, &nodes[i]);
    long sum = 0;
    for (size_t i = 0; i < 14000000; i++) {
        seed = seed * 1103515245U + 12345U;
        sum += (long)depth(root, (int)((seed >> 8) % 100000U));
    }
    printf("%ld\n", sum);
    return 0;
}
