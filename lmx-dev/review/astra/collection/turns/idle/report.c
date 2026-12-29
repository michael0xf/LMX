#include <stdio.h>
#include <stdlib.h>
unsigned long idle_save, idle_total, idle_run, idle_samples[11], idle_index;
static void __attribute__((destructor)) report(void) {
    if (!idle_run || idle_index!=11) abort();
    printf("driver_steps %lu first_end %lu extra_ten %lu\n", idle_run, idle_samples[0], idle_samples[10]-idle_samples[0]);
}
