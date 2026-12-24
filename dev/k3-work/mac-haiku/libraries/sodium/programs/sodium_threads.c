/* programs/sodium_threads.c (mac-haiku, 24 December 2026): the race of the first sodium_init from several threads, the second point of mac-opus's
   review of the package. Every thread calls sodium_init at once (the first call of the process) and then takes and frees blocks of sodium_malloc.
   With HAVE_PTHREAD, sodium_crit_enter and _leave take a mutex; without it they are empty, and two passes of the initialisation can run at once.
   One run is one process, so a race is tested by many runs: run_threads.sh counts the runs that end abnormally (a signal) or with a non-zero exit.
   The exit code is 0 where the run is clean. */
#include <pthread.h>
#include <stdio.h>
#include <sodium.h>

#define THREADS 8
#define BLOCKS 200

static void *
worker(void *arg)
{
    int i;

    (void) arg;
    if (sodium_init() < 0) {
        return (void *) 1;
    }
    for (i = 0; i < BLOCKS; i++) {
        unsigned char *block = sodium_malloc(64);

        if (block == NULL) {
            return (void *) 2;
        }
        block[0] = (unsigned char) i;
        sodium_free(block);
    }
    return NULL;
}

int
main(void)
{
    pthread_t threads[THREADS];
    void *    result;
    int       i;
    int       failed = 0;

    for (i = 0; i < THREADS; i++) {
        if (pthread_create(&threads[i], NULL, worker, NULL) != 0) {
            return 3;
        }
    }
    for (i = 0; i < THREADS; i++) {
        pthread_join(threads[i], &result);
        if (result != NULL) {
            failed = 1;
        }
    }
    return failed;
}
