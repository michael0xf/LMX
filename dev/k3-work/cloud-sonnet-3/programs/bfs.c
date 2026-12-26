/* bfs.c (cloud-sonnet-3): the pair of bfs.lm2 */
#include <stdint.h>
#include <stdio.h>

static int build(int *first, int *to, int side)
{
    int m = 0;
    uint32_t seed = 7U;
    int total = side * side;
    for (int v = 0; v < total; v++) {
        first[v] = m;
        int row = v / side, col = v % side;
        if (row > 0)
            to[m++] = v - side;
        if (row + 1 < side)
            to[m++] = v + side;
        if (col > 0)
            to[m++] = v - 1;
        if (col + 1 < side)
            to[m++] = v + 1;
        seed = seed * 1103515245U + 12345U;
        if ((seed >> 8) % 100U == 0U) {
            seed = seed * 1103515245U + 12345U;
            to[m++] = (int)((seed >> 8) % (uint32_t)total);
        }
    }
    first[total] = m;
    return m;
}

static long search(const int *first, const int *to, int *dist, int *queue, int total, int start)
{
    for (int i = 0; i < total; i++)
        dist[i] = -1;
    int head = 0, tail = 0;
    queue[tail++] = start;
    dist[start] = 0;
    long sum = 0;
    while (head < tail) {
        int v = queue[head++];
        int end_e = first[v + 1];
        for (int e = first[v]; e < end_e; e++) {
            int w = to[e];
            if (dist[w] < 0) {
                dist[w] = dist[v] + 1;
                queue[tail++] = w;
                sum += (long)dist[w];
            }
        }
    }
    return sum;
}

int main(void)
{
    static int first[90001], to[400000], dist[90000], queue[90000];
    build(first, to, 300);
    long sum = 0;
    for (int k = 0; k < 1000; k++)
        sum += search(first, to, dist, queue, 90000, k * 449 % 90000);
    printf("%ld\n", sum);
    return 0;
}
