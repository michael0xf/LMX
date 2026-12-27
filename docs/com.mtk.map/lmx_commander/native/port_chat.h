#ifndef NC_PORT_CHAT_H
#define NC_PORT_CHAT_H

/* One request per handle. The UI owns it and calls poll once per turn.
   No parser, conversation state, application credentials or automatic retry. */
#include <stdlib.h>
#include <string.h>
#include <port_curl.h>
#include <curl/multi.h>
#include <curl/urlapi.h>

typedef struct {
    CURLM *multi;
    CURL *easy;
    CURLU *url;
    struct curl_slist *headers;
    int added, paused, result;
    size_t first, used;
    char bytes[4 * CURL_MAX_WRITE_SIZE];
} nc_talk_stream;

/* Plain HTTP requires an exact local address. Check the spelling before
   libcurl normalizes decimal, octal or abbreviated IPv4 forms. */
static int nc_talk_local(const char *host)
{
    const char *end;
    if (!strncmp(host, "127.0.0.1", 9)) end = host + 9;
    else if (!strncmp(host, "[::1]", 5)) end = host + 5;
    else return 0;
    if (*end == ':') {
        unsigned port = 0;
        for (++end; *end >= '0' && *end <= '9'; ++end) {
            port = 10 * port + (unsigned)(*end - '0');
            if (port > 65535) return 0;
        }
        if (!port) return 0;
    }
    return !*end || *end == '/' || *end == '?';
}

/* Same PEM order as install/transport.lm2. Failure to verify is final. */
static int nc_talk_trust(CURL *easy)
{
    const char *pem = getenv("CURL_CA_BUNDLE");
    if (pem && *pem) return !li_text(easy, CURLOPT_CAINFO, pem);
    if (LI_EMBED_CERTS) return !li_curl_embedded(easy);
    pem = getenv("SSL_CERT_FILE");
    if (pem && *pem) return !li_text(easy, CURLOPT_CAINFO, pem);
#if LI_SYSTEM_PEM_PATHS
    static const char *const paths[] = {
        "/etc/ssl/certs/ca-certificates.crt", "/etc/pki/tls/certs/ca-bundle.crt",
        "/etc/ssl/cert.pem", "/etc/ssl/ca-bundle.pem", NULL
    };
    for (int i = 0; paths[i]; ++i) {
        FILE *file = fopen(paths[i], "rb");
        if (file) {
            fclose(file);
            return !li_text(easy, CURLOPT_CAINFO, paths[i]);
        }
    }
#endif
    return 1; /* Keep libcurl's own trust store and both verification checks. */
}

static size_t nc_talk_write(char *data, size_t size, size_t count, void *user)
{
    nc_talk_stream *s = (nc_talk_stream *)user;
    int status = li_response(s->easy);
    if (status < 200 || status >= 300 || !size || count > sizeof s->bytes / size)
        return 0;
    size_t n = size * count;
    if (memchr(data, 0, n)) return 0;
    if (n > sizeof s->bytes - s->used) {
        /* libcurl will redeliver this whole span after the UI drains us. */
        s->paused = 1;
        return CURL_WRITEFUNC_PAUSE;
    }
    memcpy(s->bytes + s->used, data, n);
    s->used += n;
    return n;
}

static void nc_talk_close(void *handle)
{
    nc_talk_stream *s = (nc_talk_stream *)handle;
    if (!s) return;
    if (s->added) curl_multi_remove_handle(s->multi, s->easy);
    if (s->easy) curl_easy_cleanup(s->easy);
    if (s->multi) curl_multi_cleanup(s->multi);
    if (s->url) curl_url_cleanup(s->url);
    curl_slist_free_all(s->headers);
    free(s);
    curl_global_cleanup();
}

static int nc_talk_header(nc_talk_stream *s, const char *line)
{
    struct curl_slist *next = curl_slist_append(s->headers, line);
    if (!next) return 0;
    s->headers = next;
    return 1;
}

static void *nc_talk_start(const char *endpoint, const char *json)
{
    if (!endpoint || !json || !*json || strpbrk(endpoint, " \r\n\t\\#")) return NULL;
    int secure = !strncmp(endpoint, "https://", 8);
    if (!secure && (strncmp(endpoint, "http://", 7) || !nc_talk_local(endpoint + 7)))
        return NULL;
    if (curl_global_init(CURL_GLOBAL_DEFAULT)) return NULL;
    nc_talk_stream *s = (nc_talk_stream *)calloc(1, sizeof *s);
    if (!s) { curl_global_cleanup(); return NULL; }
    s->url = curl_url();
    s->multi = curl_multi_init();
    CURL *e = s->easy = curl_easy_init();
    if (!e || !s->multi || !s->url ||
        curl_url_set(s->url, CURLUPART_URL, endpoint, CURLU_DISALLOW_USER) ||
        !nc_talk_header(s, "Content-Type: application/json") ||
        !nc_talk_header(s, "Accept: application/json, text/event-stream") ||
        !nc_talk_header(s, "Expect:") ||
        curl_multi_setopt(s->multi, CURLMOPT_QUICK_EXIT, 1L) ||
        curl_easy_setopt(e, CURLOPT_CURLU, s->url) ||
        li_text(e, CURLOPT_PROTOCOLS_STR, secure ? "https" : "http") ||
        li_long(e, CURLOPT_DISALLOW_USERNAME_IN_URL, 1) ||
        li_long(e, CURLOPT_FOLLOWLOCATION, 0) ||
        li_long(e, CURLOPT_NOSIGNAL, 1) ||
        li_long(e, CURLOPT_FAILONERROR, 1) ||
        li_long(e, CURLOPT_SSL_VERIFYPEER, 1) ||
        li_long(e, CURLOPT_SSL_VERIFYHOST, 2) ||
        (secure && !nc_talk_trust(e)) ||
        li_text(e, CURLOPT_PROXY, "") ||
        li_long(e, CURLOPT_CONNECTTIMEOUT, 12) ||
        li_long(e, CURLOPT_TIMEOUT, 300) ||
        li_long(e, CURLOPT_LOW_SPEED_LIMIT, 1) ||
        li_long(e, CURLOPT_LOW_SPEED_TIME, 90) ||
        curl_easy_setopt(e, CURLOPT_HTTPHEADER, s->headers) ||
        curl_easy_setopt(e, CURLOPT_COPYPOSTFIELDS, json) ||
        curl_easy_setopt(e, CURLOPT_WRITEFUNCTION, nc_talk_write) ||
        curl_easy_setopt(e, CURLOPT_WRITEDATA, (void *)s) ||
        curl_multi_add_handle(s->multi, e)) {
        nc_talk_close(s);
        return NULL;
    }
    s->added = 1;
    return s;
}

/* Raw bytes. A UTF-8 code point or a protocol record can span calls.
   Return buffered data before reporting even a failed transfer. */
static int nc_talk_poll(void *handle, char *out, size_t cap)
{
    nc_talk_stream *s = (nc_talk_stream *)handle;
    if (!out || !cap) return -2;
    out[0] = 0;
    if (!s || cap < 2) return -2;
    if (s->first == s->used && !s->result) {
        s->first = s->used = 0;
        if (s->paused) {
            s->paused = 0;
            if (curl_easy_pause(s->easy, CURLPAUSE_CONT)) s->result = -2;
        }
        int running = 0;
        if (!s->result && curl_multi_perform(s->multi, &running)) s->result = -2;
        if (!s->result && !running) {
            int left;
            CURLMsg *msg = curl_multi_info_read(s->multi, &left);
            int code = li_response(s->easy);
            s->result = msg && msg->msg == CURLMSG_DONE && !msg->data.result &&
                code >= 200 && code < 300 ? -1 : -2;
        }
    }
    size_t n = s->used - s->first;
    if (!n) return s->result;
    if (n >= cap) n = cap - 1;
    memcpy(out, s->bytes + s->first, n);
    s->first += n;
    out[n] = 0;
    return (int)n;
}
#endif
