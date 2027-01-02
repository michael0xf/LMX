// The first page belongs to the linker. A batch starts on the second page.
// All worker instances share this structure, but each value has one writer.
#include <stddef.h>
#include <stdint.h>

enum { page_size = 65536, max_items = 65536, max_workers = 4, chunk = 128 };
struct batch {
    uint32_t cursor;
    uint32_t completed;
    uint32_t finished_mask;
    uint32_t reserved[13];
    double values[max_items];
};
_Static_assert(offsetof(struct batch, values) == 64, "Wasm/JS header mismatch");
_Static_assert(page_size + sizeof(struct batch) <= 10 * page_size, "Wasm memory too small");

static inline void square(struct batch *b, uint32_t i) {
    const double x = b->values[i];
    b->values[i] = x * x;
}

__attribute__((export_name("run")))
uint32_t run(uint32_t count, uint32_t rank, uint32_t workers) {
    if (count > max_items || workers > max_workers || workers > count || rank >= workers)
        return 0;
    struct batch *b = (struct batch *)(uintptr_t)page_size;
    // Give each worker its own first item. Pull the rest from an atomic queue.
    square(b, rank);
    uint32_t done = 1;
    for (;;) {
        uint32_t start = __atomic_fetch_add(&b->cursor, chunk, __ATOMIC_RELAXED);
        if (start >= count) break;
        uint32_t end = start + chunk;
        if (end > count) end = count;
        for (uint32_t i = start; i < end; ++i)
            square(b, i);
        done += end - start;
    }
    __atomic_fetch_add(&b->completed, done, __ATOMIC_RELEASE);
    __atomic_fetch_or(&b->finished_mask, 1u << rank, __ATOMIC_RELEASE);
    return done;
}
