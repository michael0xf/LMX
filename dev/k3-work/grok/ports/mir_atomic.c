/* c2m does not load libatomic.so.1 by -latomic. Provide the five sized doors. */
#include <stdint.h>

unsigned int __atomic_load_4(void *place, int order)
{
    (void)order;
    return *(volatile unsigned int *)place;
}

uint64_t __atomic_load_8(void *place, int order)
{
    (void)order;
    return *(volatile uint64_t *)place;
}

void __atomic_store_4(void *place, unsigned int value, int order)
{
    (void)order;
    *(volatile unsigned int *)place = value;
}

void __atomic_store_8(void *place, uint64_t value, int order)
{
    (void)order;
    *(volatile uint64_t *)place = value;
}

unsigned int __atomic_exchange_4(void *place, unsigned int value, int order)
{
    unsigned int old = *(volatile unsigned int *)place;
    (void)order;
    *(volatile unsigned int *)place = value;
    return old;
}
