#ifndef LMX_WASI_NETWORK_CLIENT_H
#define LMX_WASI_NETWORK_CLIENT_H
/* Both SSH and chat explicitly disable use of a proxy. The embedded archive
   was built with CURL_DISABLE_PROXY and has no CURLOPT_PROXY handler. Only
   accept an empty proxy setting in that case. Preserve all other errors. */
#include <curl_abi.h>
#include <curl/curl.h>
#include <libssh2.h>
#include <stdint.h>
#include <errno.h>

static inline CURLcode nc_curl_option(CURLcode status, CURLoption option, uintptr_t value) {
    if (status == CURLE_UNKNOWN_OPTION && option == CURLOPT_PROXY &&
        value && !*(const char *)value) return CURLE_OK;
    return status;
}
#undef curl_easy_setopt
#define curl_easy_setopt(easy,opt,arg) __extension__ ({ \
    CURLoption nc_opt = (opt); \
    __auto_type nc_arg = (arg); \
    nc_curl_option((curl_easy_setopt)((easy), nc_opt, nc_arg), nc_opt, (uintptr_t)nc_arg); \
})

/* port_ssh.h keeps the curl multi handle alive while libssh2 borrows
   CURLINFO_ACTIVESOCKET. No host handle or credential crosses into Node. */
ssize_t wt_send(int fd, const void *data, size_t n, int flags);
ssize_t wt_recv(int fd, void *data, size_t n, int flags);
static LIBSSH2_RECV_FUNC(nc_tcp_ssh_read) {
    (void)abstract;
    ssize_t rc = wt_recv(socket, buffer, length, flags);
    return rc < 0 ? -errno : rc;
}
static LIBSSH2_SEND_FUNC(nc_tcp_ssh_write) {
    (void)abstract;
    ssize_t rc = wt_send(socket, buffer, length, flags);
    return rc < 0 ? -errno : rc;
}
static inline LIBSSH2_SESSION *nc_tcp_ssh_open(void) {
    LIBSSH2_SESSION *session = libssh2_session_init();
    if (session) {
        libssh2_session_callback_set2(session, LIBSSH2_CALLBACK_RECV, (libssh2_cb_generic *)nc_tcp_ssh_read);
        libssh2_session_callback_set2(session, LIBSSH2_CALLBACK_SEND, (libssh2_cb_generic *)nc_tcp_ssh_write);
    }
    return session;
}
#undef libssh2_session_init
#define libssh2_session_init() nc_tcp_ssh_open()
#endif
