#include "redirect.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define CHECK(expr) do { if (!(expr)) { \
    fprintf(stderr, "SSH transfer test at line %d failed: %s\n", __LINE__, #expr); return 1; \
} } while (0)

/* Test only the route from a curl CONNECT_ONLY socket to libssh2's
   identification string. This fixture uses no login or authentication. */
int main(int argc, char **argv) {
    CHECK(argc == 2);
    CHECK(!curl_global_init(CURL_GLOBAL_DEFAULT));
    CHECK(!libssh2_init(0));
    CURLM *multi = curl_multi_init();
    CURL *easy = curl_easy_init();
    CHECK(multi && easy);
    CHECK(!curl_easy_setopt(easy, CURLOPT_CONNECT_ONLY, 1L));
    CHECK(curl_easy_setopt(easy, CURLOPT_PROXY, "http://127.0.0.1:8080") == CURLE_UNKNOWN_OPTION);
    CHECK(!curl_easy_setopt(easy, CURLOPT_PROXY, ""));
    CHECK(!curl_easy_setopt(easy, CURLOPT_NOSIGNAL, 1L));
    CHECK(!curl_easy_setopt(easy, CURLOPT_CONNECTTIMEOUT_MS, 2000L));
    CHECK(!curl_easy_setopt(easy, CURLOPT_URL, argv[1]));
    CHECK(!curl_multi_add_handle(multi, easy));
    int running;
    do {
        CHECK(!curl_multi_perform(multi, &running));
        if (running) CHECK(!curl_multi_poll(multi, NULL, 0, 50, NULL));
    } while (running);
    CURLMsg *msg = curl_multi_info_read(multi, &running);
    CHECK(msg && msg->msg == CURLMSG_DONE && !msg->data.result);
    curl_socket_t fd;
    CHECK(!curl_easy_getinfo(easy, CURLINFO_ACTIVESOCKET, &fd) && fd != CURL_SOCKET_BAD);
    LIBSSH2_SESSION *session = libssh2_session_init();
    CHECK(session);
    libssh2_session_set_blocking(session, 0);
    CHECK(libssh2_session_handshake(session, fd) == LIBSSH2_ERROR_EAGAIN);
    /* Do not race the identification reader for the test response. */
    CHECK(nc_tcp_ssh_write(fd, "?", 1, 0, NULL) == 1);
    unsigned char buf[8];
    int done = 0;
    for (int i = 0; i < 400 && !done; i++) {
        int n = nc_tcp_ssh_read(fd, buf, sizeof buf, 0, NULL);
        if (n == -EAGAIN) {
            struct timespec delay = { .tv_nsec = 5000000 };
            nanosleep(&delay, NULL);
        } else {
            CHECK(n == 1 && buf[0] == '!');
            done = 1;
        }
    }
    CHECK(done);
    CHECK(!libssh2_session_free(session));
    curl_multi_remove_handle(multi, easy);
    curl_easy_cleanup(easy);
    curl_multi_cleanup(multi);
    libssh2_exit();
    curl_global_cleanup();
    puts("Commander SSH transport: curl CONNECT_ONLY and libssh2 identification over loopback passed");
    return 0;
}
