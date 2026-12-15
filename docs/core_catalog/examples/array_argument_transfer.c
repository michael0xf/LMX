#include <assert.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>

/* Only the Array properties used by this example are represented here. */
typedef struct IntArray {
    size_t length;
    int *storage;
} IntArray;

static void native_set_first(int values[])
{
    values[0] = 99;
}

static void copy_first(IntArray *int_arr, const IntArray *actual)
{
    assert(int_arr->length == actual->length);
    memmove(int_arr->storage, actual->storage,
            int_arr->length * sizeof *int_arr->storage);
    int_arr->storage[0] = 77;
}

static void borrow_first(IntArray *int_arr)
{
    /* The C function receives the elements, not the Array descriptor. */
    native_set_first(int_arr->storage);
}

int main(void)
{
    int source_storage[] = {10, 20};
    int copy_storage[] = {0, 0};
    IntArray source = {2, source_storage};
    IntArray copied = {2, copy_storage};
    int *original_storage = source.storage;
    int *destination_storage = copied.storage;

    copy_first(&copied, &source);
    assert(copied.storage[0] == 77);
    assert(source.storage[0] == 10);
    assert(copied.storage == destination_storage);
    assert(copied.length == 2);
    borrow_first(&source);
    assert(source.storage[0] == 99);
    assert(source.storage == original_storage);
    assert(source.length == 2);
    assert(copied.storage[0] == 77);
    assert(source.storage[1] == 20 && copied.storage[1] == 20);
    puts("copied=77 originalAfterCopy=10 originalAfterBorrow=99");
    return 0;
}
