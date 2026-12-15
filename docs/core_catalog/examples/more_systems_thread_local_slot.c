#include <assert.h>
#include <stdio.h>
#include "tinycthread.h"

int main(void) {
    tss_t key;
    int counter = 42;
    assert(tss_create(&key, NULL) == thrd_success);
    assert(tss_get(key) == NULL);
    assert(tss_set(key, &counter) == thrd_success);
    assert(tss_get(key) == &counter && *(int *)tss_get(key) == 42);
    assert(tss_set(key, NULL) == thrd_success);
    assert(tss_get(key) == NULL);
    tss_delete(key);
    puts("thread-local slot: 42, then empty");
    return 0;
}
