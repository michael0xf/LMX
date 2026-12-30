/* Only the POSIX calls used by LMX Platform on the DJGPP target. */
#ifndef LMX_DOS_PTHREAD_H
#define LMX_DOS_PTHREAD_H
#ifndef __DJGPP__
#error This adapter is for the DJGPP DPMI target only
#endif
#include <stddef.h>
#include <time.h>
#include <errno.h>
#ifndef ETIMEDOUT
#define ETIMEDOUT 66
#endif

#define CLOCK_MONOTONIC 1
struct timespec { time_t tv_sec; long tv_nsec; };
int clock_gettime(int clock_id, struct timespec *out);
int nanosleep(const struct timespec *interval, struct timespec *remaining);

typedef struct lmx_carrier *pthread_t;
typedef struct { void *base; size_t bytes; } pthread_attr_t;
typedef unsigned pthread_key_t;
typedef struct { pthread_t owner; } pthread_mutex_t;
#define PTHREAD_MUTEX_INITIALIZER { NULL }
typedef struct { unsigned waiting; } pthread_cond_t;
typedef struct { int clock_id; } pthread_condattr_t;

int pthread_attr_init(pthread_attr_t *attr);
int pthread_attr_setstacksize(pthread_attr_t *attr, size_t bytes);
int pthread_attr_destroy(pthread_attr_t *attr);
int pthread_getattr_np(pthread_t thread, pthread_attr_t *attr);
int pthread_attr_getstack(const pthread_attr_t *attr, void **base, size_t *bytes);
int pthread_create(pthread_t *out, const pthread_attr_t *attr,
                   void *(*entry)(void *), void *arg);
int pthread_detach(pthread_t thread);
pthread_t pthread_self(void);

int pthread_key_create(pthread_key_t *key, void (*destroy)(void *));
void *pthread_getspecific(pthread_key_t key);
int pthread_setspecific(pthread_key_t key, const void *value);

int pthread_mutex_init(pthread_mutex_t *mutex, const void *attr);
int pthread_mutex_lock(pthread_mutex_t *mutex);
int pthread_mutex_unlock(pthread_mutex_t *mutex);
int pthread_mutex_destroy(pthread_mutex_t *mutex);
int pthread_condattr_init(pthread_condattr_t *attr);
int pthread_condattr_setclock(pthread_condattr_t *attr, int clock_id);
int pthread_condattr_destroy(pthread_condattr_t *attr);
int pthread_cond_init(pthread_cond_t *cond, const pthread_condattr_t *attr);
int pthread_cond_signal(pthread_cond_t *cond);
int pthread_cond_timedwait(pthread_cond_t *cond, pthread_mutex_t *mutex,
                           const struct timespec *until);
int pthread_cond_destroy(pthread_cond_t *cond);

#endif
