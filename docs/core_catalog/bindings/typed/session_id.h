#ifndef LMX_TLS_SESSION_ID_H
#define LMX_TLS_SESSION_ID_H
#include <mbedtls/ssl.h>

/* The C function returns a pointer to an array of 32 bytes. Expose the
 * first byte, keeping the const qualifier and the session's ownership.
 * The number of used bytes comes from mbedtls_ssl_session_get_id_len. */
static inline const unsigned char *lmx_session_id_bytes(const mbedtls_ssl_session *session)
{
    return *mbedtls_ssl_session_get_id(session);
}
#endif
