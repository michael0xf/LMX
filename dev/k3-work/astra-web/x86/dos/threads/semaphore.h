#ifndef LMX_DOS_SEMAPHORE_H
#define LMX_DOS_SEMAPHORE_H
#ifndef LMX_DOS_FULL_THREADS
#error The process-local semaphore adapter requires LMX_DOS_FULL_THREADS
#endif
#include <pthread.h>
#include <limits.h>
#define SEM_VALUE_MAX INT_MAX
typedef struct {
    pthread_mutex_t mutex;
    pthread_cond_t changed;
    unsigned count;
} sem_t;

int sem_init(sem_t *sem, int shared, unsigned count);
int sem_post(sem_t *sem);
int sem_wait(sem_t *sem);
int sem_timedwait(sem_t *sem, const struct timespec *until);
int sem_trywait(sem_t *sem);
int sem_getvalue(sem_t *sem, int *value);
int sem_destroy(sem_t *sem);
#endif
