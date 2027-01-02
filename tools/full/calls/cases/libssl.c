#include "common.h"
typedef struct ssl_method_st SSL_METHOD;
typedef struct ssl_ctx_st SSL_CTX;
typedef struct ssl_st SSL;
extern const SSL_METHOD *TLS_client_method(void);
extern SSL_CTX *SSL_CTX_new(const SSL_METHOD *);
extern SSL *SSL_new(SSL_CTX *);
extern void SSL_set_connect_state(SSL *);
extern int SSL_in_before(const SSL *);
extern int SSL_is_init_finished(const SSL *);
extern void SSL_free(SSL *);
extern void SSL_CTX_free(SSL_CTX *);

int main(void)
{
    SSL_CTX *ctx = SSL_CTX_new(TLS_client_method());
    CHECK(ctx);
    SSL *s = SSL_new(ctx);
    CHECK(s);
    SSL_set_connect_state(s);
    printf("%d %d", SSL_in_before(s), SSL_is_init_finished(s));
    SSL_free(s);
    SSL_CTX_free(ctx);
    return 0;
}
