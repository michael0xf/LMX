#include "common.h"
#include "noise.h"
#include "curl/curl.h"

int main(void)
{
    CHECK(disk_activity());

    CHECK(!curl_global_init(CURL_GLOBAL_ALL));
    CURLU *url = curl_url();
    CHECK(url);
    CHECK(!curl_url_set(url, CURLUPART_URL, "https://lmx.test:8080/a/../b?q=42", 0));
    const CURLUPart parts[] = {CURLUPART_HOST, CURLUPART_PORT, CURLUPART_PATH, CURLUPART_QUERY};
    for (int i = 0; i < 4; i++) {
        char *value = NULL;
        CHECK(!curl_url_get(url, parts[i], &value, 0) && value);
        printf("%s%s", i ? " " : "", value);
        curl_free(value);
    }
    curl_url_cleanup(url);
    curl_global_cleanup();
    return 0;
}
