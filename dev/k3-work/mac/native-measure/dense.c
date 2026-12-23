/* mac, 23 December 2026: the same 2000 "address -> row" entries in a dense array sorted by address (fable_pc's form):
   fill, sort, one binary search of each. The addresses are taken out of order, as a builder meets them. */
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
typedef struct { const void * address; const void * row; } entry;
static int by_address(const void * a, const void * b) {
    const char * x = ((const entry *)a)->address; const char * y = ((const entry *)b)->address;
    return x < y ? -1 : x > y;
}
int main(void) {
    enum { COUNT = 2000, TIMES = 200 };
    static char places[COUNT];
    static entry table[COUNT];
    int i, t; size_t found = 0;
    clock_t began = clock();
    for (t = 0; t < TIMES; t++) {
        for (i = 0; i < COUNT; i++) { table[i].address = places + (size_t)i * 977 % COUNT; table[i].row = &table[i]; }
        qsort(table, COUNT, sizeof(entry), by_address);
    }
    clock_t sorted = clock();
    for (t = 0; t < TIMES; t++) for (i = 0; i < COUNT; i++) {
        entry key = { places + i, 0 };
        found += bsearch(&key, table, COUNT, sizeof(entry), by_address) != 0;
    }
    clock_t looked = clock();
    printf("dense array of %d: fill and sort %.0f us, one look-up of each %.0f us, %zu bytes (found %zu)\n", COUNT,
           1e6 * (sorted - began) / CLOCKS_PER_SEC / TIMES, 1e6 * (looked - sorted) / CLOCKS_PER_SEC / TIMES,
           sizeof(table), found / TIMES);
    return 0;
}
