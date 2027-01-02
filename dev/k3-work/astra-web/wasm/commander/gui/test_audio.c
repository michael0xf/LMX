/* Check the actual editor and music transport bindings without a sound card.
 * The Node fixture consumes PCM and verifies samples and format. */
#include <port_apps.h>
#include <stdio.h>
#include <fcntl.h>
#define TEST(expr) do { if (!(expr)) { fprintf(stderr, "audio failed: %s\n", #expr); return 1; } } while (0)
int main(int argc, char **argv) {
    float values[] = { -0.75f, 0.25f, 0.125f, 0.75f };
    NcNodeStream *stream = nc_au_device(16000, 2);
    TEST(stream && nc_au_alive(stream) && nc_au_room(stream) == 8192);
    TEST(nc_au_push(stream, values, 2, 2.0));
    TEST(nc_au_pending(stream) == 2 && nc_au_room(stream) == 8190);
    TEST(!nc_au_push(stream, values, 1, NAN));
    nc_au_stop(stream);
    if (argc > 1) {
        int fd = open(argv[1], O_RDONLY);
        TEST(fd >= 0);
        ma_engine engine = {0};
        ma_sound sound = {0};
        float seconds;
        TEST(ma_engine_init(NULL, &engine) == MA_SUCCESS);
        TEST(nc_audio_open(&engine, fd, 0, &sound) == MA_SUCCESS);
        TEST(ma_sound_get_length_in_seconds(&sound, &seconds) == MA_SUCCESS && seconds > 1);
        TEST(ma_sound_start(&sound) == MA_SUCCESS);
        TEST(ma_sound_stop(&sound) == MA_SUCCESS);
        TEST(ma_sound_seek_to_second(&sound, 0.5f) == MA_SUCCESS);
        TEST(ma_sound_get_cursor_in_seconds(&sound, &seconds) == MA_SUCCESS && seconds == 0.5f);
        TEST(ma_sound_start(&sound) == MA_SUCCESS);
        nc_audio_close(&sound);
        ma_engine_uninit(&engine);
        close(fd);
    }
    return 0;
}
