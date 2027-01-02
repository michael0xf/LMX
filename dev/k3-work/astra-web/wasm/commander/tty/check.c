/* Device boundary exercised with the unmodified native terminal port. */
#include <stdint.h>
#include <unistd.h>
#include <time.h>
#include <port_linux.h>

#define CHECK(expr) do { if (!(expr)) { fprintf(stderr, "check failed: %s (errno=%d)\n", #expr, errno); return 1; } } while (0)

int main(int argc, char **argv) {
    NcLineSettings saved;
    CHECK(isatty(1) && tcgetattr(0, &saved) == 0);
    NcLineSettings raw = saved;
    raw.c_lflag &= ~(ECHO | ICANON | IEXTEN | ISIG);
    raw.c_iflag &= ~(IXON | ICRNL | INLCR | IGNCR | ISTRIP);
    raw.c_cc[VMIN] = 1;
    raw.c_cc[VTIME] = 0;
    CHECK(tcsetattr(0, TCSANOW, &raw) == 0);
    nc_capture(&saved);
    NcWindowSize size;
    CHECK(ioctl(0, TIOCGWINSZ, &size) == 0 && size.ws_col == 96 && size.ws_row == 24);
    NcInputPoll p = {0, POLLIN, 0};
    CHECK(poll(&p, 1, 0) == 0);
    struct timespec before, after;
    CHECK(clock_gettime(CLOCK_MONOTONIC, &before) == 0);
    CHECK(poll(&p, 1, 55) == 0);
    CHECK(clock_gettime(CLOCK_MONOTONIC, &after) == 0);
    CHECK((after.tv_sec - before.tv_sec) * 1000000000LL +
          after.tv_nsec - before.tv_nsec >= 50000000LL);
    fputs("\033[?1049h", stdout);
    nc_frame_begin(size.ws_col, size.ws_row, 0);
    CHECK(nc_frame_line(3, 5, 6, 41));
    for (const char *glyph = "Привет"; *glyph; glyph += 2) nc_frame_glyph(glyph, 2, 1);
    nc_frame_finish(3, 11);
    nc_frame_close();
    puts("READY");
    fflush(stdout);
    if (argc > 1 && !strcmp(argv[1], "trap")) __builtin_trap();
    if (argc > 1 && !strcmp(argv[1], "stop")) {
        CHECK(poll(&p, 1, -1) == 1 && (p.revents & POLLHUP));
        return 0;
    }
    const char input[] = "\033[A\003\032\t\177\r\033[<0;7;9M\033[200~Привет\033[201~";
    for (size_t i=0; i<sizeof input-1; ++i) {
        unsigned char ch;
        CHECK(poll(&p, 1, 3000) == 1 && p.revents == POLLIN);
        CHECK(read(0, &ch, 1) == 1 && ch == (unsigned char)input[i]);
    }
    puts("BYTES");
    fflush(stdout);
    CHECK(poll(&p, 1, -1) == 0);
    CHECK(ioctl(0, TIOCGWINSZ, &size) == 0 && size.ws_row == 39 && size.ws_col == 127);
    puts("RESIZED");
    fflush(stdout);
    unsigned char bytes[4000];
    int received = 0;
    while (received < 128 * 1024) {
        CHECK(poll(&p, 1, 3000) == 1);
        int n = read(0, bytes, sizeof bytes);
        CHECK(n > 0);
        for (int k=0; k<n; k++) CHECK(bytes[k] == (received++ & 255));
    }
    puts("PASTED");
    nc_restore();
    return 0;
}
