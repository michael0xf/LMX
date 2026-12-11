#ifndef MORE_SYSTEMS_DYAD_CALLBACK_H
#define MORE_SYSTEMS_DYAD_CALLBACK_H
#include "dyad.h"
static void more_systems_dyad_destroyed(dyad_Event *event) {
    int *count = event->udata;
    ++*count;
}
#endif
