/* POSIX subset for LMX Platform and its optional DJGPP libraries. */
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
#ifndef __struct_timespec_defined
#define __struct_timespec_defined
#ifndef _STRUCT_TIMESPEC
#define _STRUCT_TIMESPEC
#endif
struct timespec { time_t tv_sec; long tv_nsec; };
#endif
int clock_gettime(int clock_id, struct timespec *out);
int nanosleep(const struct timespec *interval, struct timespec *remaining);

typedef struct lmx_carrier *pthread_t;
#ifdef LMX_DOS_FULL_THREADS
#include <sched.h>
#define CLOCK_REALTIME 0
typedef int clockid_t;
typedef unsigned int useconds_t;
typedef struct { void *base; size_t bytes; int detached; } pthread_attr_t;
#define PTHREAD_CREATE_JOINABLE 0
#define PTHREAD_CREATE_DETACHED 1
#define PTHREAD_MUTEX_NORMAL 0
#define PTHREAD_MUTEX_DEFAULT PTHREAD_MUTEX_NORMAL
#define PTHREAD_MUTEX_RECURSIVE 1
#define PTHREAD_MUTEX_ERRORCHECK 2
typedef struct { int type; } pthread_mutexattr_t;
typedef struct { pthread_t owner; unsigned depth; int type; } pthread_mutex_t;
#define PTHREAD_MUTEX_INITIALIZER { NULL, 0, PTHREAD_MUTEX_DEFAULT }
typedef struct { unsigned waiting; int clock_id; } pthread_cond_t;
#define PTHREAD_COND_INITIALIZER { 0, CLOCK_REALTIME }
typedef struct { pthread_mutex_t mutex; int done; } pthread_once_t;
#define PTHREAD_ONCE_INIT { PTHREAD_MUTEX_INITIALIZER, 0 }
typedef struct {
    pthread_mutex_t mutex;
    pthread_cond_t changed;
    pthread_t writer;
    unsigned readers;
} pthread_rwlock_t;
#define PTHREAD_RWLOCK_INITIALIZER { PTHREAD_MUTEX_INITIALIZER, PTHREAD_COND_INITIALIZER, NULL, 0 }
#define PTHREAD_DESTRUCTOR_ITERATIONS 4
int pthread_attr_setdetachstate(pthread_attr_t *attr, int detached);
int pthread_join(pthread_t thread, void **result);
int pthread_equal(pthread_t a, pthread_t b);
int pthread_once(pthread_once_t *once, void (*init)(void));
void pthread_exit(void *result) __attribute__((noreturn));
int pthread_setname_np(pthread_t thread, const char *name);
int pthread_getname_np(pthread_t thread, char *name, size_t size);
int pthread_mutexattr_init(pthread_mutexattr_t *attr);
int pthread_mutexattr_settype(pthread_mutexattr_t *attr, int type);
int pthread_mutexattr_gettype(const pthread_mutexattr_t *attr, int *type);
int pthread_mutexattr_destroy(pthread_mutexattr_t *attr);
int pthread_mutex_trylock(pthread_mutex_t *mutex);
int pthread_cond_wait(pthread_cond_t *cond, pthread_mutex_t *mutex);
int pthread_cond_broadcast(pthread_cond_t *cond);
int pthread_rwlock_init(pthread_rwlock_t *rw, const void *attr);
int pthread_rwlock_destroy(pthread_rwlock_t *rw);
int pthread_rwlock_rdlock(pthread_rwlock_t *rw);
int pthread_rwlock_wrlock(pthread_rwlock_t *rw);
int pthread_rwlock_tryrdlock(pthread_rwlock_t *rw);
int pthread_rwlock_trywrlock(pthread_rwlock_t *rw);
int pthread_rwlock_unlock(pthread_rwlock_t *rw);
#else
typedef struct { void *base; size_t bytes; } pthread_attr_t;
typedef void pthread_mutexattr_t;
typedef struct { pthread_t owner; } pthread_mutex_t;
#define PTHREAD_MUTEX_INITIALIZER { NULL }
typedef struct { unsigned waiting; } pthread_cond_t;
#endif
typedef struct { int clock_id; } pthread_condattr_t;
typedef unsigned pthread_key_t;
#ifdef LMX_DOS_FULL_THREADS
int pthread_key_delete(pthread_key_t key);
#endif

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

int pthread_mutex_init(pthread_mutex_t *mutex, const pthread_mutexattr_t *attr);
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
