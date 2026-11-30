/* Tiny MIDI fixture authored for this regression; no SoundFont or device needed. */
#include <stdio.h>
#include <stdlib.h>
#include <limits.h>
#include <string.h>
#include "tsf.h"
#include "tml.h"

#define CHECK(condition) do { if (!(condition)) { \
    fprintf(stderr, "MIDI check failed at line %d: %s\n", __LINE__, #condition); \
    return 1; } } while (0)

static const unsigned char midi[] = {
    'M', 'T', 'h', 'd', 0, 0, 0, 6, 0, 0, 0, 1, 0, 96,
    'M', 'T', 'r', 'k', 0, 0, 0, 30,
    0, 0xff, 0x51, 3, 7, 0xa1, 0x20, /* 500000 us per quarter note */
    0, 0xc0, 5,                       /* program */
    0, 0xb0, 7, 100,                  /* channel volume */
    0, 0xe0, 0, 64,                   /* centered pitch bend */
    0, 0x90, 60, 100,                 /* middle C */
    96, 0x80, 60, 0,                  /* one quarter note later */
    0, 0xff, 0x2f, 0                  /* end of track */
};

/* 17.6 billion ms from a 17-byte track: must fail before a float-to-int cast. */
static const unsigned char excessive_time[] = {
    'M', 'T', 'h', 'd', 0, 0, 0, 6, 0, 0, 0, 1, 0, 1,
    'M', 'T', 'r', 'k', 0, 0, 0, 17,
    0, 0xff, 0x51, 3, 0xff, 0xff, 0xff,
    0xbf, 0xff, 0x7f, 0x90, 60, 100, /* delta 0xFFFFF */
    0, 0xff, 0x2f, 0
};

struct memory_input { const unsigned char *data; size_t size, position; };

static int reject_tick_wrap(void)
{
    const size_t count = 4097, track_size = 7 + count * 6 + 4;
    unsigned char *input, *out;
    tml_message *result;
    size_t i;
    if (UINT_MAX != 4294967295UL) return 0; /* This fixture exercises 32-bit ticks. */
    input = (unsigned char *)malloc(22 + track_size);
    if (!input) return 1;
    memcpy(input, excessive_time, 22);
    for (i = 0; i < 4; ++i) input[18 + i] = (unsigned char)((unsigned long)track_size >> (24 - i * 8));
    out = input + 22;
    /* Zero tempo keeps timestamps small while absolute ticks exceed UINT32_MAX. */
    { const unsigned char tempo[] = { 0, 0xff, 0x51, 3, 0, 0, 0 };
      memcpy(out, tempo, sizeof(tempo)); out += sizeof(tempo); }
    for (i = 0; i < count; ++i) {
        const unsigned char note[] = { 0xbf, 0xff, 0x7f, 0x90, 60, 100 };
        memcpy(out, note, sizeof(note)); out += sizeof(note);
    }
    { const unsigned char end[] = { 0, 0xff, 0x2f, 0 };
      memcpy(out, end, sizeof(end)); }
    result = tml_load_memory(input, (int)(22 + track_size));
    free(input);
    if (result) { tml_free(result); return 1; }
    return 0;
}

static int read_input(void *data, void *destination, unsigned int requested)
{
    struct memory_input *input = (struct memory_input *)data;
    size_t count = requested;
    if (count > input->size - input->position) count = input->size - input->position;
    if (count) memcpy(destination, input->data + input->position, count);
    input->position += count;
    return (int)count;
}

static int verify_and_release(tml_message *first)
{
    tml_message *event = first;
    int channels = -1, programs = -1, notes = -1, failed = 0;
    unsigned int first_note = 99, length = 99;
    static const unsigned char expected[] = {
        TML_SET_TEMPO, TML_PROGRAM_CHANGE, TML_CONTROL_CHANGE,
        TML_PITCH_BEND, TML_NOTE_ON, TML_NOTE_OFF
    };
    size_t i;
    if (!first) return 1;
    if (tml_get_info(first, &channels, &programs, &notes, &first_note, &length) != 1 ||
        channels != 1 || programs != 1 || notes != 1 || first_note != 0 || length != 500)
        failed = 1;
    for (i = 0; i < sizeof(expected) && event; ++i, event = event->next) {
        if (event->type != expected[i] || event->time != (i == 5 ? 500U : 0U)) failed = 1;
        switch (event->type) {
        case TML_SET_TEMPO:
            if (tml_get_tempo_value(event) != 500000) failed = 1;
            break;
        case TML_PROGRAM_CHANGE:
            if (event->channel || event->data.bytes.first.program != 5) failed = 1;
            break;
        case TML_CONTROL_CHANGE:
            if (event->data.bytes.first.control != 7 || event->data.bytes.second.control_value != 100) failed = 1;
            break;
        case TML_PITCH_BEND:
            if (event->data.pitch_bend != 8192) failed = 1;
            break;
        case TML_NOTE_ON:
        case TML_NOTE_OFF:
            if (event->channel || event->data.bytes.first.key != 60 ||
                event->data.bytes.second.velocity != (event->type == TML_NOTE_ON ? 100 : 0)) failed = 1;
            if (tml_get_tempo_value(event) != 0) failed = 1;
            break;
        default: failed = 1;
        }
    }
    if (i != sizeof(expected) || event != NULL) failed = 1;
    tml_free(first); /* Free the original head exactly once, after traversal. */
    return failed;
}

int main(int argc, char **argv)
{
    struct memory_input input = { midi, sizeof(midi), 0 };
    struct tml_stream stream = { &input, read_input };
    struct tsf_stream tsf_input = { &input, read_input, NULL };
    unsigned char invalid[sizeof(midi)];
    FILE *file;
    tml_message *from_file;
    CHECK(argc == 2);
    CHECK(verify_and_release(tml_load_memory(midi, (int)sizeof(midi))) == 0);
    CHECK(verify_and_release(tml_load(&stream)) == 0);
    input.position = 0;
    CHECK(verify_and_release(tml_load_tsf_stream(&tsf_input)) == 0);
    file = fopen(argv[1], "wb");
    CHECK(file != NULL);
    if (fwrite(midi, 1, sizeof(midi), file) != sizeof(midi)) {
        fclose(file); remove(argv[1]); return 1;
    }
    CHECK(fclose(file) == 0);
    from_file = tml_load_filename(argv[1]);
    CHECK(remove(argv[1]) == 0);
    CHECK(verify_and_release(from_file) == 0);

    CHECK(tml_load_memory(NULL, (int)sizeof(midi)) == NULL);
    CHECK(tml_load_memory(midi, -1) == NULL);
    CHECK(tml_load_memory(midi, 13) == NULL);
    CHECK(tml_load_memory(excessive_time, (int)sizeof(excessive_time)) == NULL);
    CHECK(reject_tick_wrap() == 0);
    CHECK(tml_load(NULL) == NULL);
    CHECK(tml_load_tsf_stream(NULL) == NULL);
    stream.read = NULL;
    CHECK(tml_load(&stream) == NULL);
    CHECK(tml_get_tempo_value(NULL) == 0);
    tml_free(NULL);

    memcpy(invalid, midi, sizeof(midi)); invalid[0] = 'X';
    CHECK(tml_load_memory(invalid, (int)sizeof(invalid)) == NULL);
    memcpy(invalid, midi, sizeof(midi)); invalid[13] = 0; /* division must be positive */
    CHECK(tml_load_memory(invalid, (int)sizeof(invalid)) == NULL);
    memcpy(invalid, midi, sizeof(midi)); invalid[11] = 0; /* at least one track */
    CHECK(tml_load_memory(invalid, (int)sizeof(invalid)) == NULL);
    memcpy(invalid, midi, sizeof(midi)); invalid[18] = 0x80; /* unrepresentable track size */
    CHECK(tml_load_memory(invalid, (int)sizeof(invalid)) == NULL);
    memcpy(invalid, midi, sizeof(midi)); invalid[25] = 127; /* oversized meta payload */
    CHECK(tml_load_memory(invalid, (int)sizeof(invalid)) == NULL);
    memcpy(invalid, midi, sizeof(midi)); invalid[23] = 0xf0; invalid[24] = 127; /* oversized SysEx */
    CHECK(tml_load_memory(invalid, (int)sizeof(invalid)) == NULL);
    puts("TinyMidiLoader: memory, file, callbacks, tempo, payload, malformed input and release passed");
    return 0;
}
