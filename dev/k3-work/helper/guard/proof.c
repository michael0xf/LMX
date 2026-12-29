/* proof.c (helper, 29 December 2026): the check of guard.c. A chunk is given back by munmap, a new mapping is made, and the old address is read.
 * Without the guard the new mapping may take the old address and the read is silent (0). With LD_PRELOAD=guard.so the read after the return must fault. */
#include <stdio.h>
#include <sys/mman.h>
int main(void)
{
    size_t n = 65536;
    char *p = mmap(0, n, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    p[0] = 'A';
    munmap(p, n);
    char *q = mmap(0, n, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    printf("reused %d\n", q == p);
    printf("stale read %d\n", p[0]);
    return 0;
}
