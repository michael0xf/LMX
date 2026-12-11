#include <assert.h>
#include <stdio.h>
#include "curl/curl.h"
#include <string.h>

int main(void) {
    CURLU *url = curl_url();
    assert(url);
    assert(curl_url_set(url, CURLUPART_URL, "https://example.test/a/../b", 0) == CURLUE_OK);
    char *text = NULL;
    assert(curl_url_get(url, CURLUPART_PATH, &text, 0) == CURLUE_OK && strcmp(text, "/b") == 0);
    curl_free(text);
    assert(curl_url_set(url, CURLUPART_PATH, "/red blue", CURLU_URLENCODE) == CURLUE_OK);
    assert(curl_url_get(url, CURLUPART_URL, &text, 0) == CURLUE_OK);
    assert(strcmp(text, "https://example.test/red%20blue") == 0);
    curl_free(text);
    assert(curl_url_get(url, CURLUPART_PATH, &text, CURLU_URLDECODE) == CURLUE_OK);
    assert(strcmp(text, "/red blue") == 0);
    curl_free(text);
    curl_url_cleanup(url);
    puts("URL = https://example.test/red%20blue");
    return 0;
}
