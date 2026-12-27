/* Offline TLS test. Make a temporary identity, trust only that certificate
 * and check both a matching server name and a rejected name over memory BIOs. */
#include <openssl/err.h>
#include <openssl/ssl.h>
#include <openssl/x509v3.h>

static int handshake(SSL_CTX *client, SSL_CTX *server, const char *host, int match)
{
    SSL *c = SSL_new(client), *s = SSL_new(server);
    BIO *left = NULL, *right = NULL;
    int ok = 0, round;
    if (!c || !s || !SSL_set1_host(c, host)
        || !BIO_new_bio_pair(&left, 0, &right, 0))
        goto end;
    SSL_set_bio(c, left, left);
    SSL_set_bio(s, right, right);
    SSL_set_connect_state(c);
    SSL_set_accept_state(s);
    for (round = 0; round < 32; ++round) {
        int which;
        for (which = 0; which < 2; ++which) {
            SSL *peer = which ? s : c;
            int rc, error;
            if (SSL_is_init_finished(peer))
                continue;
            ERR_clear_error();
            rc = SSL_do_handshake(peer);
            if (rc == 1)
                continue;
            error = SSL_get_error(peer, rc);
            if (error != SSL_ERROR_WANT_READ && error != SSL_ERROR_WANT_WRITE) {
                ok = !match && peer == c && error == SSL_ERROR_SSL
                    && SSL_get_verify_result(c) == X509_V_ERR_HOSTNAME_MISMATCH;
                goto end;
            }
        }
        if (SSL_is_init_finished(c) && SSL_is_init_finished(s)) {
            ok = match && SSL_get_verify_result(c) == X509_V_OK;
            break;
        }
    }
end:
    SSL_free(c);
    SSL_free(s);
    return ok;
}

int main(void)
{
    EVP_PKEY *key = EVP_PKEY_Q_keygen(NULL, NULL, "ED25519");
    X509 *cert = X509_new();
    X509_EXTENSION *san = X509V3_EXT_conf_nid(NULL, NULL, NID_subject_alt_name,
                                             "DNS:db.example.invalid");
    SSL_CTX *c = SSL_CTX_new(TLS_client_method());
    SSL_CTX *s = SSL_CTX_new(TLS_server_method());
    int ok = 0;
    if (!key || !cert || !san || !c || !s || !X509_set_version(cert, 2)
        || !ASN1_INTEGER_set(X509_get_serialNumber(cert), 1)
        || !X509_gmtime_adj(X509_getm_notBefore(cert), -60)
        || !X509_gmtime_adj(X509_getm_notAfter(cert), 3600)
        || !X509_NAME_add_entry_by_txt(X509_get_subject_name(cert), "CN",
            MBSTRING_ASC, (const unsigned char *)"db.example.invalid", -1, -1, 0)
        || !X509_set_issuer_name(cert, X509_get_subject_name(cert))
        || !X509_add_ext(cert, san, -1) || !X509_set_pubkey(cert, key)
        || !X509_sign(cert, key, NULL)
        || !SSL_CTX_use_certificate(s, cert) || !SSL_CTX_use_PrivateKey(s, key)
        || !X509_STORE_add_cert(SSL_CTX_get_cert_store(c), cert))
        goto end;
    SSL_CTX_set_verify(c, SSL_VERIFY_PEER, NULL);
    ok = handshake(c, s, "db.example.invalid", 1)
        && handshake(c, s, "wrong.example.invalid", 0);
end:
    if (!ok)
        ERR_print_errors_fp(stderr);
    SSL_CTX_free(s);
    SSL_CTX_free(c);
    X509_EXTENSION_free(san);
    X509_free(cert);
    EVP_PKEY_free(key);
    return ok ? 0 : 1;
}
