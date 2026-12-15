/* check.py supplies the wrappers generated from curl.lm2 and a local file. */
#include <assert.h>

static size_t sink(char *ptr, size_t size, size_t count, void *context)
{
    (void)ptr;
    *(size_t *)context += size * count;
    return size * count;
}

int main(int argc, char **argv)
{
    assert(argc == 2);
    assert(curl_global_init(CURL_GLOBAL_DEFAULT) == CURLE_OK);
    CURL *easy = curl_easy_init();
    CURLM *multi = curl_multi_init();
    size_t received = 0;
    assert(easy && multi);
    assert(lmx_curl_multi_setopt_max_total_connections(multi, 6L) == CURLM_OK);
    assert(lmx_curl_easy_setopt_url(easy, argv[1]) == CURLE_OK);
    assert(lmx_curl_easy_setopt_timeout_ms(easy, 1500L) == CURLE_OK);
    assert(lmx_curl_easy_setopt_writefunction(easy, sink) == CURLE_OK);
    assert(lmx_curl_easy_setopt_writedata(easy, &received) == CURLE_OK);
    assert(curl_easy_perform(easy) == CURLE_OK);

    curl_off_t bytes = -1;
    double seconds = -1;
    long status = -1;
    assert(lmx_curl_easy_getinfo_size_download_t(easy, &bytes) == CURLE_OK);
    assert(lmx_curl_easy_getinfo_total_time(easy, &seconds) == CURLE_OK);
    assert(lmx_curl_easy_getinfo_response_code(easy, &status) == CURLE_OK);
    /* A local file has no HTTP response code. */
    assert(bytes == 4096 && received == 4096 && seconds >= 0 && status == 0);
    curl_easy_cleanup(easy);
    curl_multi_cleanup(multi);
    curl_global_cleanup();
    puts("libcurl: eight calls on a local file passed");
    return 0;
}
