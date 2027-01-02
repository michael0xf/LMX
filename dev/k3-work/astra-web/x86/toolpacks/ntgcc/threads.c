/* Call the out-of-line libatomic entry even when the compiler has a builtin. */
#include <pthread.h>
#include <stdio.h>

typedef unsigned long long counter_t;
extern counter_t add64(volatile void *, counter_t, int) __asm__("___atomic_fetch_add_8");
static volatile counter_t count __attribute__((aligned(8)));

static void *increment(void *arg) {
    for (int i = 0; i < 1000; ++i) add64(&count, 1, 5);
    return arg;
}
int main(void) {
    pthread_t id;
    int tag;
    void *result = NULL;
    if (pthread_create(&id, NULL, increment, &tag)) return 1;
    increment(NULL);
    if (pthread_join(id, &result) || result != &tag || count != 2000) return 2;
    puts("winpthreads and 64-bit atomic increments OK");
    return 0;
}
