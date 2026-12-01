/* Manual allocation-failure regression; compile against the generated tml.h.
 * This translation unit owns its test-only TML_IMPLEMENTATION and allocator.
 * Do not link it with the production TinySoundFont archive. */
#include <stdlib.h>
#include <stdio.h>
static int live_allocations, allocation_step, fail_at;
static void *tracked_malloc(size_t size) {
    void *result;
    if (++allocation_step == fail_at) return NULL;
    result = malloc(size);
    if (result) ++live_allocations;
    return result;
}
static void tracked_free(void *pointer) {
    if (pointer) --live_allocations;
    free(pointer);
}
static void *tracked_realloc(void *pointer, size_t size) {
    void *result;
    int is_new = pointer == NULL;
    if (++allocation_step == fail_at) return NULL;
    result = realloc(pointer, size);
    if (result && is_new) ++live_allocations;
    return result;
}
#define TML_MALLOC tracked_malloc
#define TML_REALLOC tracked_realloc
#define TML_FREE tracked_free
#define TML_IMPLEMENTATION
#include "tml.h"
#undef TML_IMPLEMENTATION
#define main midi_public_regression
#include "midi_check.c"
#undef main
int main(int argc, char **argv) {
    int i;
    if (midi_public_regression(argc, argv) || live_allocations) return 1;
    for (i = 1; i <= 24; ++i) {
        tml_message *result;
        fail_at = i; allocation_step = 0;
        result = tml_load_memory(midi, (int)sizeof(midi));
        tml_free(result);
        if (live_allocations) { fprintf(stderr,"MIDI allocation failure %d leaked %d blocks\n",i,live_allocations); return 1; }
        allocation_step = 0;
        result = tml_load_memory(excessive_time, (int)sizeof(excessive_time));
        tml_free(result);
        if (live_allocations) { fprintf(stderr,"MIDI timing failure %d leaked %d blocks\n",i,live_allocations); return 1; }
        allocation_step = 0;
        (void)reject_tick_wrap();
        if (live_allocations) { fprintf(stderr,"MIDI tick failure %d leaked %d blocks\n",i,live_allocations); return 1; }
    }
    puts("MIDI lifetime probe: all observed allocations balanced across success, invalid input, timing rejection and 24 injected failure positions");
    return 0;
}
