#ifndef LMX_INSTALL_PORT_CURL_H
#define LMX_INSTALL_PORT_CURL_H

/* The statically linked curl library uses Mbed TLS. The port supplies the
   native file handle and callback ABI, including the C vararg types. */
#include "https/curl_abi.h"
#include <curl/curl.h>
#include <install_ca.h>
#include <stdio.h>
#include <fcntl.h>

typedef struct {
    FILE *file;
    size_t used;
    size_t limit;
} li_sink;

#ifdef _WIN32
#define LI_SYSTEM_PEM_PATHS 0
#include <windows.h>
#include <io.h>
#include <sys/stat.h>
static inline int li_part_remove(const char *path) {
    WCHAR name[4096];
    return MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, path, -1, name, 4096)
        && DeleteFileW(name);
}
static inline FILE *li_part_create(const char *path) {
    WCHAR name[4096];
    int fd;
    FILE *file;
    if (!MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, path, -1, name, 4096)) return NULL;
    fd = _wopen(name, _O_WRONLY | _O_CREAT | _O_EXCL | _O_BINARY, _S_IREAD | _S_IWRITE);
    if (fd < 0) return NULL;
    file = _fdopen(fd, "wb");
    if (!file) { _close(fd); li_part_remove(path); }
    return file;
}
static inline int li_part_clear(FILE *file) {
    return !fflush(file) && !_chsize(_fileno(file), 0) && !fseek(file, 0, SEEK_SET);
}
#else
#define LI_SYSTEM_PEM_PATHS 1
#include <unistd.h>
static inline int li_part_remove(const char *path) {
    return unlink(path) == 0;
}
static inline FILE *li_part_create(const char *path) {
    int fd = open(path, O_WRONLY | O_CREAT | O_EXCL, 0600);
    FILE *file;
    if (fd < 0) return NULL;
    file = fdopen(fd, "wb");
    if (!file) { close(fd); li_part_remove(path); }
    return file;
}
static inline int li_part_clear(FILE *file) {
    return !fflush(file) && !ftruncate(fileno(file), 0) && !fseek(file, 0, SEEK_SET);
}
#endif

/* Enforce the bound even without Content-Length, and across HTTP retries. */
static size_t li_part_write(char *p, size_t size, size_t count, void *arg) {
    li_sink *sink = (li_sink *)arg;
    size_t n;
    if (!size || count > (sink->limit - sink->used) / size) return 0;
    n = fwrite(p, 1, size * count, sink->file);
    sink->used += n;
    return n;
}
static inline CURL *li_curl_start(li_sink *sink) {
    CURL *easy = curl_easy_init();
    if (!easy) return NULL;
    if (curl_easy_setopt(easy, CURLOPT_WRITEFUNCTION, li_part_write) ||
        curl_easy_setopt(easy, CURLOPT_WRITEDATA, (void *)sink)) {
        curl_easy_cleanup(easy);
        return NULL;
    }
    return easy;
}
static inline int li_long(CURL *easy, CURLoption option, long n) {
    return curl_easy_setopt(easy, option, n);
}
static inline int li_text(CURL *easy, CURLoption option, const char *value) {
    return curl_easy_setopt(easy, option, value);
}
static inline int li_offset(CURL *easy, CURLoption option, size_t offset) {
    return curl_easy_setopt(easy, option, (curl_off_t)offset);
}
static inline int li_curl_embedded(CURL *easy) {
#if LI_EMBED_CERTS
    struct curl_blob blob;
    blob.data = (void *)li_public_roots;
    blob.len = sizeof li_public_roots - 1;
    blob.flags = CURL_BLOB_NOCOPY;
    return curl_easy_setopt(easy, CURLOPT_CAINFO_BLOB, &blob);
#else
    (void)easy;
    return CURLE_SSL_CACERT_BADFILE;
#endif
}
static inline int li_response(CURL *easy) {
    long status = 0;
    if (curl_easy_getinfo(easy, CURLINFO_RESPONSE_CODE, &status)) return 0;
    return (int)status;
}
#endif
