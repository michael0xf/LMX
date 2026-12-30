/* Real HTTP and HTTPS requests through the guest's packet driver, answered inside
   QEMU. No route to the Internet or server listening on the host. */
#include <stdio.h>
#include <string.h>
#include <curl/curl.h>
#include <libssh2.h>
#include <llhttp.h>
#include <dyad.h>

unsigned _stklen = 2U * 1024 * 1024;
static char received[64];
static size_t used;

static size_t collect(char *s, size_t size, size_t n, void *arg)
{
    size_t length = size * n;
    (void)arg;
    if (length >= sizeof received - used) return 0;
    memcpy(received + used, s, length);
    used += length;
    return length;
}

static llhttp_t http;
static int body(llhttp_t *parser, const char *bytes, size_t n)
{
    return collect((char *)bytes, 1, n, parser) == n ? 0 : -1;
}
static void request(dyad_Event *ev)
{
    dyad_writef(ev->stream, "GET /lmx HTTP/1.0\r\n\r\n");
}
static void response(dyad_Event *ev)
{
    if (llhttp_execute(&http, ev->data, ev->size) != HPE_OK) dyad_close(ev->stream);
}
static void report(dyad_Event *ev)
{
    printf("dyad %s\n", ev->msg);
}

static int disk_activity(void)
{
    /* In this isolated guest NOISE.SYS samples disk interrupts. Read
       from the test image before asking for TLS and SSH random bytes.
       No file contents are passed to the random generator. */
    FILE *f = fopen("CHECK.EXE", "rb");
    if (!f) return 11;
    for (int i = 0; i < 1024; ++i) {
        unsigned char block[512];
        if (fseek(f, (i % 300) * 512, SEEK_SET) ||
            fread(block, 1, sizeof block, f) != sizeof block) return 12;
    }
    fclose(f);
    return 0;
}

int main(void)
{
    setvbuf(stdout, NULL, _IONBF, 0);
    llhttp_settings_t settings;
    llhttp_settings_init(&settings);
    settings.on_body = body;
    llhttp_init(&http, HTTP_RESPONSE, &settings);
    dyad_init();
    dyad_Stream *s = dyad_newStream();
    dyad_addListener(s, DYAD_EVENT_CONNECT, request, NULL);
    dyad_addListener(s, DYAD_EVENT_DATA, response, NULL);
    dyad_addListener(s, DYAD_EVENT_ERROR, report, NULL);
    dyad_setTimeout(s, 8);
    puts("Watt-32 connect");
    if (dyad_connect(s, "10.0.2.100", 8080)) return 6;
    while (dyad_getStreamCount()) dyad_update();
    dyad_shutdown();
    if (llhttp_finish(&http) != HPE_OK || llhttp_get_status_code(&http) != 200 ||
        strcmp(received,"LMX FreeDOS")) return 7;
    puts("Watt-32, dyad and llhttp PASS");
    memset(received, 0, sizeof received);
    used = 0;
    if (disk_activity()) return 11;
    if (libssh2_init(0) != 0) return 2;
    printf("libssh2 %s\n", libssh2_version(0));
    libssh2_exit();
    CURLcode initial = curl_global_init(CURL_GLOBAL_ALL);
    printf("curl init %d\n", (int)initial);
    if (initial) return 3;
    printf("%s\n", curl_version());
    for (int trusted = 0; trusted <= 1; ++trusted) {
        if (disk_activity()) return 11;
        CURL *curl = curl_easy_init();
        if (!curl) return 4;
        char error[CURL_ERROR_SIZE] = {0};
        if (curl_easy_setopt(curl, CURLOPT_ERRORBUFFER, error) ||
            curl_easy_setopt(curl, CURLOPT_CAINFO, trusted ? "TEST.PEM" : "OTHER.PEM") ||
            curl_easy_setopt(curl, CURLOPT_URL, "https://10.0.2.100:8080/lmx") ||
            curl_easy_setopt(curl, CURLOPT_TIMEOUT, 15L) ||
            curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION, collect)) return 8;
        CURLcode rc = curl_easy_perform(curl);
        long status = 0, verify = -1;
        curl_easy_getinfo(curl, CURLINFO_RESPONSE_CODE, &status);
        curl_easy_getinfo(curl, CURLINFO_SSL_VERIFYRESULT, &verify);
        curl_easy_cleanup(curl);
        printf("HTTPS curl %d status %ld err %s bytes %u\n", (int)rc, status, error, (unsigned)used);
        if (!trusted) {
            if (rc != CURLE_PEER_FAILED_VERIFICATION || status || used) return 9;
        } else if (rc != CURLE_OK || verify || status != 200 || strcmp(received,"LMX FreeDOS"))
            return 5;
    }
    curl_global_cleanup();
    puts("LMX DOS network PASS");
    return 0;
}
