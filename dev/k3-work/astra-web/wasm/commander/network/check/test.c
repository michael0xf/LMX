#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <lmx_http_loop.h>

#define CHECK(expr) do { if (!(expr)) { \
    fprintf(stderr, "network test at line %d failed: %s\n", __LINE__, #expr); exit(1); \
} } while (0)
static const char request[] = "GET /hello HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n";
static const char header[] = "HTTP/1.1 200 OK\r\nContent-Length: 131073\r\nConnection: close\r\n\r\n";
static unsigned char reply[sizeof header - 1 + 131073];
static size_t request_size, response_size;
static int accepted, finished, refused;

static void respond(dyad_Event *e) {
    CHECK(request_size + e->size <= sizeof request - 1);
    CHECK(memcmp(e->data, request + request_size, e->size) == 0);
    request_size += e->size;
    if (request_size == sizeof request - 1) {
        dyad_write(e->stream, reply, sizeof reply);
        dyad_end(e->stream);
    }
}

static void incoming(dyad_Event *e) {
    CHECK(++accepted == 1);
    CHECK(dyad_getPort(e->remote) > 0);
    CHECK(!strcmp(dyad_getAddress(e->remote), "127.0.0.1"));
    dyad_addListener(e->remote, DYAD_EVENT_DATA, respond, NULL);
}

static void connected(dyad_Event *e) {
    CHECK(!strcmp(dyad_getAddress(e->stream), "127.0.0.1"));
    dyad_setNoDelay(e->stream, 1);
    dyad_write(e->stream, request, sizeof request - 1);
}

static void received(dyad_Event *e) {
    CHECK(response_size + e->size <= sizeof reply);
    CHECK(!memcmp(e->data, reply + response_size, e->size));
    response_size += e->size;
}
static void eof(dyad_Event *e) { finished = 1; }
static void failed(dyad_Event *e) { refused = 1; }

int main(void) {
    memcpy(reply, header, sizeof header - 1);
    for (size_t i = sizeof header - 1; i < sizeof reply; ++i) reply[i] = (unsigned char)i;
    lmx_http_loop *a = lmx_http_open(), *b = lmx_http_open();
    CHECK(a && b && !lmx_http_count(a) && !lmx_http_count(b));
    dyad_Stream *listener = lmx_http_stream(a);
    dyad_addListener(listener, DYAD_EVENT_ACCEPT, incoming, NULL);
    CHECK(!dyad_listenEx(listener, "127.0.0.1", 0, 8));
    int port = dyad_getPort(listener);
    CHECK(port > 0);
    CHECK(dyad_listenEx(lmx_http_stream(b), "127.0.0.1", port, 8) == -1);
    lmx_http_poll(b, 0, 1);
    CHECK(lmx_http_count(a) == 1 && !lmx_http_count(b));
    dyad_Stream *client = lmx_http_stream(b);
    dyad_addListener(client, DYAD_EVENT_CONNECT, connected, NULL);
    dyad_addListener(client, DYAD_EVENT_DATA, received, NULL);
    dyad_addListener(client, DYAD_EVENT_CLOSE, eof, NULL);
    CHECK(!dyad_connect(client, "localhost", port));
    double end = dyad_getTime() + 5;
    while (!finished && dyad_getTime() < end) {
        lmx_http_poll(a, .005, 1);
        lmx_http_poll(b, .005, 1);
    }
    CHECK(finished && accepted && response_size == sizeof reply);
    lmx_http_close(a);
    dyad_Stream *late = lmx_http_stream(b);
    dyad_addListener(late, DYAD_EVENT_ERROR, failed, NULL);
    CHECK(!dyad_connect(late, "127.0.0.1", port));
    while (!refused && dyad_getTime() < end) lmx_http_poll(b, .01, 1);
    CHECK(refused);
    lmx_http_close(b);
    puts("Dyad WASI: separate actor loops, HTTP exchange (128 KiB + 1), EOF, busy port and refused connection passed");
    return 0;
}
