#include <pthread.h>
#include <sched.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

/* The generic libatomic ABI carries a byte count and copies values through pointers. */
extern void __atomic_load(size_t, const volatile void *, void *, int);
extern void __atomic_store(size_t, volatile void *, const void *, int);
extern void __atomic_exchange(size_t, volatile void *, const void *, void *, int);

enum { acquire_order = 2, release_order = 3, acquire_release_order = 4 };
enum { exchanges_per_thread = 2000, exchange_total = 2 * exchanges_per_thread };

typedef struct {
    void *published;
    int payload;
} publication;

typedef struct {
    int32_t current;
    int32_t old[2][exchanges_per_thread];
    pthread_mutex_t mutex;
    pthread_cond_t condition;
    int ready;
    int released;
    int aborted;
    int midpoint;
} exchange_state;

typedef struct {
    exchange_state *state;
    int index;
} exchange_argument;

static void *exchange_worker(void *argument) {
    exchange_argument *worker = argument;
    exchange_state *state = worker->state;
    int i;
    pthread_mutex_lock(&state->mutex);
    ++state->ready;
    pthread_cond_broadcast(&state->condition);
    while (!state->released)
        pthread_cond_wait(&state->condition, &state->mutex);
    if (state->aborted) {
        pthread_mutex_unlock(&state->mutex);
        return NULL;
    }
    pthread_mutex_unlock(&state->mutex);
    for (i = 0; i < exchanges_per_thread; ++i) {
        int32_t next = worker->index * exchanges_per_thread + i + 1;
        __atomic_exchange(sizeof(next), &state->current, &next, &state->old[worker->index][i],
                          acquire_release_order);
        if (i == exchanges_per_thread / 2 - 1) {
            pthread_mutex_lock(&state->mutex);
            ++state->midpoint;
            pthread_cond_broadcast(&state->condition);
            while (state->midpoint < 2)
                pthread_cond_wait(&state->condition, &state->mutex);
            pthread_mutex_unlock(&state->mutex);
        }
        if ((i % 128) == 0)
            sched_yield();
    }
    return NULL;
}

static int concurrent_exchange(void) {
    exchange_state state = {0};
    exchange_argument arguments[2] = {{&state, 0}, {&state, 1}};
    pthread_t threads[2];
    unsigned char seen[exchange_total + 1] = {0};
    int created = 0, bad = 0, i, j;
    int32_t final = 0;
    if (pthread_mutex_init(&state.mutex, NULL) != 0)
        return 1;
    if (pthread_cond_init(&state.condition, NULL) != 0) {
        pthread_mutex_destroy(&state.mutex);
        return 1;
    }
    for (i = 0; i < 2; ++i) {
        if (pthread_create(&threads[i], NULL, exchange_worker, &arguments[i]) != 0) {
            bad = 1;
            break;
        }
        ++created;
    }
    pthread_mutex_lock(&state.mutex);
    while (!bad && state.ready < 2)
        pthread_cond_wait(&state.condition, &state.mutex);
    state.aborted = bad;
    state.released = 1;
    pthread_cond_broadcast(&state.condition);
    pthread_mutex_unlock(&state.mutex);
    for (i = 0; i < created; ++i) {
        void *result = NULL;
        if (pthread_join(threads[i], &result) != 0)
            _Exit(5);
        if (result != NULL)
            bad = 1;
    }
    if (created != 2)
        bad = 1;
    if (!bad) {
        for (i = 0; i < 2; ++i) {
            for (j = 0; j < exchanges_per_thread; ++j) {
                int32_t value = state.old[i][j];
                if (value < 0 || value > exchange_total || seen[value])
                    bad = 1;
                else
                    seen[value] = 1;
            }
        }
        __atomic_load(sizeof(final), &state.current, &final, acquire_order);
        if (final < 0 || final > exchange_total || seen[final])
            bad = 1;
        else
            seen[final] = 1;
        for (i = 0; i <= exchange_total; ++i)
            if (!seen[i])
                bad = 1;
    }
    if (pthread_cond_destroy(&state.condition) != 0 || pthread_mutex_destroy(&state.mutex) != 0)
        bad = 1;
    return bad;
}

static void *receive(void *argument) {
    publication *state = argument;
    void *observed = NULL;
    unsigned int attempt;
    for (attempt = 0; attempt < 10000000U && observed == NULL; ++attempt) {
        __atomic_load(sizeof(observed), &state->published, &observed, acquire_order);
        if (observed == NULL && (attempt % 1024U) == 0U)
            sched_yield();
    }
    if (observed != (void *)&state->payload || observed == NULL || *(int *)observed != 1234)
        return (void *)1;
    return NULL;
}

int main(void) {
    int32_t integer = 0, integer_in = 41, integer_next = 42, integer_old = 0, integer_got = 0;
    size_t count = 0, count_in = 7, count_next = 9, count_old = 0, count_got = 0;
    int first = 1, second = 2;
    void *pointer = NULL, *pointer_in = &first, *pointer_next = &second, *pointer_old = NULL, *pointer_got = NULL;
    publication state = {NULL, 0};
    void *message = &state.payload;
    pthread_t thread;
    void *thread_result = NULL;

    __atomic_store(sizeof(integer), &integer, &integer_in, release_order);
    __atomic_exchange(sizeof(integer), &integer, &integer_next, &integer_old, acquire_release_order);
    __atomic_load(sizeof(integer), &integer, &integer_got, acquire_order);
    __atomic_store(sizeof(count), &count, &count_in, release_order);
    __atomic_exchange(sizeof(count), &count, &count_next, &count_old, acquire_release_order);
    __atomic_load(sizeof(count), &count, &count_got, acquire_order);
    __atomic_store(sizeof(pointer), &pointer, &pointer_in, release_order);
    __atomic_exchange(sizeof(pointer), &pointer, &pointer_next, &pointer_old, acquire_release_order);
    __atomic_load(sizeof(pointer), &pointer, &pointer_got, acquire_order);
    if (integer_old != 41 || integer_got != 42 || count_old != 7 || count_got != 9 ||
        pointer_old != &first || pointer_got != &second)
        return 1;
    if (concurrent_exchange() != 0)
        return 4;
    if (pthread_create(&thread, NULL, receive, &state) != 0)
        return 2;
    state.payload = 1234;
    __atomic_store(sizeof(message), &state.published, &message, release_order);
    if (pthread_join(thread, &thread_result) != 0)
        _Exit(5);
    if (thread_result != NULL)
        return 3;
    puts("libatomic generic PASS int32=41/42 size_t=7/9 pointer=old/new "
         "exchange_old_unique=4000 final_completes=4001 publication=1234");
    return 0;
}
