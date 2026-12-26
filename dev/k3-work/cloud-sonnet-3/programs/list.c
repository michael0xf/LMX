/* list.c (cloud-sonnet-3): the pair of list.lm2 */
#include <stdint.h>
#include <stdio.h>

typedef struct node { int value; struct node *next; } node;

static long sum_list(const node *head)
{
    long s = 0;
    for (const node *c = head; c != 0; c = c->next)
        s += (long)c->value;
    return s;
}

static void bump(node *head, int by)
{
    for (node *c = head; c != 0; c = c->next)
        c->value = c->value + by;
}

int main(void)
{
    static node nodes[1000];
    static int order[1000];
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
        node *p = &nodes[order[i]];
        p->value = order[i];
        p->next = &nodes[order[i + 1]];
    }
    nodes[order[999]].value = order[999];
    node *head = &nodes[order[0]];
    long sum = 0;
    for (int round = 0; round < 200000; round++) {
        bump(head, round % 3);
        sum += sum_list(head);
        node *prev = 0, *cur = head;
        while (cur != 0) {
            node *nx = cur->next;
            cur->next = prev;
            prev = cur;
            cur = nx;
        }
        head = prev;
    }
    printf("%ld\n", sum);
    return 0;
}
