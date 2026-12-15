#include <pthread.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    void *pointer;
    size_t value;
} slot;

static pthread_key_t key;
static pthread_once_t key_once = PTHREAD_ONCE_INIT;
static pthread_mutex_t mutex = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t condition = PTHREAD_COND_INITIALIZER;
static int key_error, once_calls, ready, released, failure, destructors;
static slot *worker_slots[2];

static void destroy_slot(void *value) {
    pthread_mutex_lock(&mutex);
    ++destructors;
    pthread_mutex_unlock(&mutex);
    free(value);
}

static void make_key(void) {
    ++once_calls;
    key_error = pthread_key_create(&key, destroy_slot);
}

static slot *new_slot(void) {
    slot *value;
    if (pthread_once(&key_once, make_key) != 0 || key_error != 0 ||
        pthread_getspecific(key) != NULL)
        return NULL;
    value = calloc(1, sizeof(*value));
    if (value == NULL)
        return NULL;
    if (pthread_setspecific(key, value) != 0) {
        free(value);
        return NULL;
    }
    return value;
}

static void *worker(void *argument) {
    size_t index = *(size_t *)argument;
    slot *value = new_slot();
    int bad = value == NULL;
    if (!bad) {
        bad = value->pointer != NULL || value->value != 0 ||
              pthread_getspecific(key) != value;
        value->pointer = value;
        value->value = index + 1;
    }
    pthread_mutex_lock(&mutex);
    if (bad)
        failure = 1;
    worker_slots[index] = value;
    ++ready;
    pthread_cond_broadcast(&condition);
    while (!released)
        pthread_cond_wait(&condition, &mutex);
    pthread_mutex_unlock(&mutex);
    if (!bad && (pthread_getspecific(key) != value ||
                 value->pointer != value || value->value != index + 1))
        bad = 1;
    return bad ? (void *)1 : NULL;
}

int main(void) {
    pthread_t threads[2];
    size_t indices[2] = {0, 1};
    slot *main_slot = new_slot();
    int created = 0, bad = 0, i;
    if (main_slot == NULL || main_slot->pointer != NULL || main_slot->value != 0 ||
        pthread_getspecific(key) != main_slot) {
        fprintf(stderr, "main TLS initialization failed\n");
        return 1;
    }
    main_slot->pointer = main_slot;
    main_slot->value = 100;
    for (i = 0; i < 2; ++i) {
        if (pthread_create(&threads[i], NULL, worker, &indices[i]) != 0) {
            bad = 1;
            break;
        }
        ++created;
    }
    pthread_mutex_lock(&mutex);
    while (!bad && ready < 2)
        pthread_cond_wait(&condition, &mutex);
    if (failure || created != 2 || worker_slots[0] == NULL || worker_slots[1] == NULL ||
        worker_slots[0] == worker_slots[1] || worker_slots[0] == main_slot ||
        worker_slots[1] == main_slot || pthread_getspecific(key) != main_slot ||
        main_slot->pointer != main_slot || main_slot->value != 100)
        bad = 1;
    released = 1;
    pthread_cond_broadcast(&condition);
    pthread_mutex_unlock(&mutex);
    for (i = 0; i < created; ++i) {
        void *result = NULL;
        if (pthread_join(threads[i], &result) != 0 || result != NULL)
            bad = 1;
    }
    if (once_calls != 1 || destructors != 2 || pthread_getspecific(key) != main_slot ||
        main_slot->pointer != main_slot || main_slot->value != 100)
        bad = 1;
    if (pthread_setspecific(key, NULL) != 0)
        bad = 1;
    free(main_slot);
    if (pthread_key_delete(key) != 0)
        bad = 1;
    if (bad) {
        fprintf(stderr, "pthread TLS FAIL once=%d ready=%d destructors=%d\n",
                once_calls, ready, destructors);
        return 1;
    }
    printf("pthread TLS PASS once=1 zero=3 distinct=3 stable=3 destructors=2\n");
    return 0;
}
