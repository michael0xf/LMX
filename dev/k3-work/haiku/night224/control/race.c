/* The planted control of the thread section (haiku, 27 December 2026): two threads add to one counter with no lock.
   ThreadSanitizer must REPORT it (with ASLR off). Compiled with the thread section's own flags, see control.sh. */
#include <pthread.h>
#include <stdio.h>

static int counter;

static void *bump(void *arg)
{
    int i;
    (void)arg;
    for (i = 0; i < 1000; i++)
        counter++;
    return 0;
}

int main(void)
{
    pthread_t a, b;
    pthread_create(&a, 0, bump, 0);
    pthread_create(&b, 0, bump, 0);
    pthread_join(a, 0);
    pthread_join(b, 0);
    printf("%d\n", counter);
    return 0;
}
