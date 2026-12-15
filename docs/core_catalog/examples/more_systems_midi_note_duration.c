#include <assert.h>
#include <stdio.h>
#include "tml.h"
#include "more_systems_fixtures.h"

int main(void) {
    tml_message *first = tml_load_memory(more_systems_midi, MORE_SYSTEMS_MIDI_SIZE);
    assert(first && first->type == TML_NOTE_ON && first->time == 0);
    assert(first->data.bytes.first.key == 60 && first->data.bytes.second.velocity == 100);
    assert(first->next && first->next->type == TML_NOTE_OFF && first->next->time == 500);
    assert(first->next->data.bytes.first.key == 60 && first->next->next == NULL);
    int channels = 0, programs = 0, notes = 0;
    unsigned int start = 99, duration = 0;
    assert(tml_get_info(first, &channels, &programs, &notes, &start, &duration) == 1);
    assert(channels == 1 && notes == 1 && start == 0 && duration == 500);
    tml_free(first);
    puts("MIDI: note 60 lasts 500 ms");
    return 0;
}
