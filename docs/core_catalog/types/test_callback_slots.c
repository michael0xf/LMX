/* C99 regression: a function-pointer output slot is not a callback value. */
#include "jansson.h"
#include <stdio.h>
#include <stdlib.h>

static int checks;
static int callback_calls;
static void *probe_malloc(size_t n) { ++callback_calls; return malloc(n); }
static void *probe_realloc(void *p, size_t n) { ++callback_calls; return realloc(p, n); }
static void probe_free(void *p) { ++callback_calls; free(p); }

#define CHECK(condition) do { ++checks; if (!(condition)) return checks; } while (0)

typedef void function_type(int);
typedef function_type *function_pointer_type;
static int received;
static void receive(int value) { received = value; }
static void direct(function_type *f) { f(17); }
static void fill(function_pointer_type *slot) { *slot = receive; }

int main(void) {
    json_malloc_t original_malloc, malloc_slot;
    json_realloc_t original_realloc, realloc_slot;
    json_free_t original_free, free_slot;
    json_malloc_t malloc_array[2];
    function_pointer_type function_slot = NULL;
    void *block;
    json_get_alloc_funcs2(&original_malloc, &original_realloc, &original_free);
    json_set_alloc_funcs2(probe_malloc, probe_realloc, probe_free);
    malloc_slot = NULL; realloc_slot = NULL; free_slot = NULL;
    json_get_alloc_funcs(&malloc_slot, &free_slot);
    CHECK(malloc_slot == probe_malloc);
    CHECK(free_slot == probe_free);
    CHECK(callback_calls == 0);
    json_get_alloc_funcs2(&malloc_slot, &realloc_slot, &free_slot);
    CHECK(malloc_slot == probe_malloc);
    CHECK(realloc_slot == probe_realloc);
    CHECK(free_slot == probe_free);
    CHECK(callback_calls == 0);
    json_get_alloc_funcs(NULL, NULL);
    json_get_alloc_funcs2(NULL, NULL, NULL);
    CHECK(callback_calls == 0);
    malloc_array[0] = NULL; malloc_array[1] = NULL;
    json_get_alloc_funcs(&malloc_array[1], &free_slot);
    CHECK(malloc_array[0] == NULL);
    CHECK(malloc_array[1] == probe_malloc);
    block = malloc_slot(8);
    CHECK(block != NULL);
    block = realloc_slot(block, 16);
    CHECK(block != NULL);
    free_slot(block);
    CHECK(callback_calls == 3);
    json_set_alloc_funcs(probe_malloc, probe_free);
    realloc_slot = probe_realloc;
    json_get_alloc_funcs2(NULL, &realloc_slot, NULL);
    CHECK(realloc_slot == NULL); /* Null pointee differs from a null slot. */
    direct(receive);            /* function_type* is a direct callback. */
    CHECK(received == 17);
    fill(&function_slot);       /* function_pointer_type* addresses a cell. */
    CHECK(function_slot == receive);
    function_slot(23);
    CHECK(received == 23);
    json_set_alloc_funcs2(original_malloc, original_realloc, original_free);
    printf("{\"checks\":%d,\"status\":\"PASS\"}\n", checks);
    return 0;
}
