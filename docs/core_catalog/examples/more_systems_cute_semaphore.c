#include <assert.h>
#include <stdio.h>
#include "cute_sync.h"

int main(void) {
    cute_semaphore_t slots = cute_semaphore_create(2);
    assert(cute_semaphore_try(&slots));
    assert(cute_semaphore_try(&slots));
    assert(!cute_semaphore_try(&slots));
    assert(cute_semaphore_post(&slots));
    assert(cute_semaphore_try(&slots));
    assert(!cute_semaphore_try(&slots));
    cute_semaphore_destroy(&slots);
    puts("semaphore: 2 permits consumed, 1 returned and consumed");
    return 0;
}
