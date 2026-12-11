#include <assert.h>
#include <stdio.h>
#include "more_systems_dyad_callback.h"

int main(void) {
    int destroyed = 0;
    dyad_init();
    dyad_setUpdateTimeout(0);
    dyad_Stream *first = dyad_newStream(), *second = dyad_newStream();
    assert(first && second && dyad_getStreamCount() == 2);
    dyad_addListener(first, DYAD_EVENT_DESTROY, more_systems_dyad_destroyed, &destroyed);
    dyad_addListener(second, DYAD_EVENT_DESTROY, more_systems_dyad_destroyed, &destroyed);
    dyad_removeListener(second, DYAD_EVENT_DESTROY, more_systems_dyad_destroyed, &destroyed);
    dyad_update();
    assert(dyad_getStreamCount() == 0 && destroyed == 1);
    dyad_shutdown();
    puts("Dyad: 2 streams released, 1 listener called");
    return 0;
}
