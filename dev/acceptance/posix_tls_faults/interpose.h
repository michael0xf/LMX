#ifndef LMX_POSIX_TLS_FAULT_INTERPOSE_H
#define LMX_POSIX_TLS_FAULT_INTERPOSE_H

/* Test-only GNU ld wrappers for generated POSIX TLS C.
   Every non-target allocation/free is passed to libc unchanged. */
#include <errno.h>
#include <pthread.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

extern int __real_pthread_key_create(pthread_key_t *, void (*)(void *));
extern void *__real_pthread_getspecific(pthread_key_t);
extern int __real_pthread_setspecific(pthread_key_t, const void *);
extern void *__real_malloc(size_t);
extern void __real_free(void *);

static const char *lmx_tls_fault_mode;
static int lmx_tls_fault_report_registered;
static int lmx_tls_fault_key_ready;
static pthread_key_t lmx_tls_fault_key;
static int lmx_tls_fault_arm_malloc;
static void *lmx_tls_fault_block;
static size_t lmx_tls_fault_bytes;
static unsigned lmx_tls_fault_key_calls;
static unsigned lmx_tls_fault_key_failures;
static unsigned lmx_tls_fault_empty_gets;
static unsigned lmx_tls_fault_tls_allocs;
static unsigned lmx_tls_fault_injected_alloc_failures;
static unsigned lmx_tls_fault_attach_calls;
static unsigned lmx_tls_fault_attach_failures;
static unsigned lmx_tls_fault_release_calls;
static unsigned lmx_tls_fault_release_failures;
static unsigned lmx_tls_fault_block_frees;
static unsigned lmx_tls_fault_other_malloc_calls;
static unsigned lmx_tls_fault_other_malloc_delegated;
static unsigned lmx_tls_fault_other_free_calls;
static unsigned lmx_tls_fault_other_free_delegated;

static const char *lmx_tls_fault_selected_mode(void) {
    if (!lmx_tls_fault_mode) {
        const char *value = getenv("LMX_TLS_FAULT_MODE");
        lmx_tls_fault_mode = value ? value : "none";
    }
    return lmx_tls_fault_mode;
}

static void lmx_tls_fault_report(void) {
    fprintf(stderr,
            "TLS_FAULT mode=%s key_calls=%u key_failures=%u empty_gets=%u tls_allocs=%u "
            "injected_alloc_failures=%u tls_alloc_bytes=%zu attach_calls=%u attach_failures=%u "
            "release_calls=%u release_failures=%u tls_block_frees=%u "
            "other_malloc_calls=%u other_malloc_delegated=%u "
            "other_free_calls=%u other_free_delegated=%u\n",
            lmx_tls_fault_selected_mode(), lmx_tls_fault_key_calls, lmx_tls_fault_key_failures,
            lmx_tls_fault_empty_gets, lmx_tls_fault_tls_allocs, lmx_tls_fault_injected_alloc_failures,
            lmx_tls_fault_bytes, lmx_tls_fault_attach_calls, lmx_tls_fault_attach_failures,
            lmx_tls_fault_release_calls, lmx_tls_fault_release_failures, lmx_tls_fault_block_frees,
            lmx_tls_fault_other_malloc_calls, lmx_tls_fault_other_malloc_delegated,
            lmx_tls_fault_other_free_calls, lmx_tls_fault_other_free_delegated);
}

static void lmx_tls_fault_register_report(void) {
    if (!lmx_tls_fault_report_registered) {
        lmx_tls_fault_report_registered = 1;
        (void)atexit(lmx_tls_fault_report);
    }
}

int __wrap_pthread_key_create(pthread_key_t *key, void (*destructor)(void *)) {
    lmx_tls_fault_key_calls++;
    lmx_tls_fault_register_report();
    if (strcmp(lmx_tls_fault_selected_mode(), "key") == 0) {
        lmx_tls_fault_key_failures++;
        return EAGAIN;
    }
    int status = __real_pthread_key_create(key, destructor);
    if (status == 0) {
        lmx_tls_fault_key = *key;
        lmx_tls_fault_key_ready = 1;
    }
    return status;
}

void *__wrap_pthread_getspecific(pthread_key_t key) {
    void *value = __real_pthread_getspecific(key);
    if (lmx_tls_fault_key_ready && key == lmx_tls_fault_key && value == NULL) {
        lmx_tls_fault_empty_gets++;
        lmx_tls_fault_arm_malloc = 1;
    }
    return value;
}

void *__wrap_malloc(size_t size) {
    if (lmx_tls_fault_arm_malloc) {
        lmx_tls_fault_arm_malloc = 0;
        lmx_tls_fault_tls_allocs++;
        lmx_tls_fault_bytes = size;
        if (strcmp(lmx_tls_fault_selected_mode(), "allocation") == 0) {
            lmx_tls_fault_injected_alloc_failures++;
            return NULL;
        }
        lmx_tls_fault_block = __real_malloc(size);
        return lmx_tls_fault_block;
    }
    lmx_tls_fault_other_malloc_calls++;
    lmx_tls_fault_other_malloc_delegated++;
    return __real_malloc(size);
}

int __wrap_pthread_setspecific(pthread_key_t key, const void *value) {
    if (lmx_tls_fault_key_ready && key == lmx_tls_fault_key) {
        if (value != NULL) {
            lmx_tls_fault_attach_calls++;
            if (strcmp(lmx_tls_fault_selected_mode(), "attach") == 0) {
                lmx_tls_fault_attach_failures++;
                return ENOMEM;
            }
        } else {
            lmx_tls_fault_release_calls++;
            if (strcmp(lmx_tls_fault_selected_mode(), "release") == 0) {
                lmx_tls_fault_release_failures++;
                return ENOMEM;
            }
        }
    }
    return __real_pthread_setspecific(key, value);
}

void __wrap_free(void *pointer) {
    if (lmx_tls_fault_block != NULL && pointer == lmx_tls_fault_block) {
        lmx_tls_fault_block_frees++;
        lmx_tls_fault_block = NULL;
    } else {
        lmx_tls_fault_other_free_calls++;
        lmx_tls_fault_other_free_delegated++;
    }
    __real_free(pointer);
}

#endif
