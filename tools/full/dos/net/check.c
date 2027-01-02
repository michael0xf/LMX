/* Offline client. OpenSSL exercises its in-memory TLS example with both
   matching and mismatched host names. No packet driver or DNS is needed. */
#include <stdio.h>
#include <string.h>
#include <openssl/ssl.h>
#include <libssh2.h>
#include <curl/curl.h>
#include <ares.h>
#include <hiredis.h>
#include <psa/crypto.h>
#include <mbedtls/base64.h>
#include <mbedtls/ssl.h>
#include <mbedtls/x509.h>

unsigned _stklen = 2U * 1024 * 1024;
extern int openssl_offline(void);

/* Feed the NOISE.SYS disk-interrupt collector, as in the Commander
   network test. No file bytes are used as seeds by the application. */
static int disk_activity(void)
{
    FILE *f = fopen("CHECK.EXE", "rb");
    unsigned char block[512];
    if (!f) return 13;
    for (int i = 0; i < 1024; ++i) {
        if (fseek(f, (i % 300) * 512L, SEEK_SET) ||
            fread(block, 1, sizeof block, f) != sizeof block) return 14;
    }
    return fclose(f);
}

static int psa_random(void *context, unsigned char *out, size_t len)
{
    (void)context;
    return psa_generate_random(out, len) == PSA_SUCCESS ? 0 : MBEDTLS_ERR_SSL_INTERNAL_ERROR;
}

static int mbedtls(void)
{
    unsigned char buf[64];
    size_t length;
    if (mbedtls_base64_encode(buf, sizeof buf, &length, (const unsigned char *)"LMX", 3)
        || length != 4 || memcmp(buf, "TE1Y", 4)) return 7;
    puts("libmbedcrypto base64 PASS");

    const char *dn = "CN=files.example.invalid";
    mbedtls_asn1_named_data *name = NULL;
    if (mbedtls_x509_string_to_names(&name, dn)
        || mbedtls_x509_dn_gets((char *)buf, sizeof buf, name) <= 0
        || strcmp((const char *)buf, dn)) return 8;
    mbedtls_asn1_free_named_data_list(&name);
    puts("libmbedx509 subject PASS");

    if (disk_activity() || psa_crypto_init() != PSA_SUCCESS) return 15;
    mbedtls_ssl_config cfg;
    mbedtls_ssl_context client;
    mbedtls_ssl_config_init(&cfg);
    mbedtls_ssl_init(&client);
    if (mbedtls_ssl_config_defaults(&cfg, MBEDTLS_SSL_IS_CLIENT, MBEDTLS_SSL_TRANSPORT_STREAM,
                                    MBEDTLS_SSL_PRESET_DEFAULT)) return 9;
    mbedtls_ssl_conf_rng(&cfg, psa_random, NULL);
    if (mbedtls_ssl_setup(&client, &cfg) ||
        mbedtls_ssl_set_hostname(&client, "files.example.invalid") ||
        !mbedtls_ssl_get_hostname(&client) ||
        strcmp(mbedtls_ssl_get_hostname(&client), "files.example.invalid")) return 9;
    mbedtls_ssl_free(&client);
    mbedtls_ssl_config_free(&cfg);
    mbedtls_psa_crypto_free();
    puts("libmbedtls client hostname PASS");
    return 0;
}

static int dns(void)
{
    ares_dns_record_t *request = NULL, *decoded = NULL;
    const char *host = NULL;
    ares_dns_rec_type_t type;
    ares_dns_class_t cls;
    unsigned char *wire = NULL;
    size_t length;
    if (ares_library_init(ARES_LIB_INIT_ALL) != ARES_SUCCESS ||
        ares_dns_record_create(&request, 1234, ARES_FLAG_RD, ARES_OPCODE_QUERY, ARES_RCODE_NOERROR) ||
        ares_dns_record_query_add(request, "files.example.invalid", ARES_REC_TYPE_AAAA, ARES_CLASS_IN) ||
        ares_dns_write(request, &wire, &length) ||
        ares_dns_parse(wire, length, 0, &decoded) ||
        ares_dns_record_get_id(decoded) != 1234 ||
        ares_dns_record_query_get(decoded, 0, &host, &type, &cls) ||
        strcmp(host, "files.example.invalid") ||
        type != ARES_REC_TYPE_AAAA || cls != ARES_CLASS_IN) return 10;
    ares_free_string(wire);
    ares_dns_record_destroy(decoded);
    ares_dns_record_destroy(request);
    ares_library_cleanup();
    puts("libcares DNS AAAA query PASS");
    return 0;
}

static int redis(void)
{
    redisReader *r = redisReaderCreate();
    const char wire[] = "*2\r\n$3\r\nLMX\r\n:198\r\n";
    void *ptr = NULL;
    if (!r || redisReaderFeed(r, wire, sizeof wire - 1) != REDIS_OK ||
        redisReaderGetReply(r, &ptr) != REDIS_OK || !ptr) return 11;
    redisReply *reply = ptr;
    if (reply->type != REDIS_REPLY_ARRAY || reply->elements != 2 ||
        reply->element[0]->type != REDIS_REPLY_STRING || strcmp(reply->element[0]->str, "LMX") ||
        reply->element[1]->type != REDIS_REPLY_INTEGER || reply->element[1]->integer != 198) return 12;
    freeReplyObject(reply);
    redisReaderFree(r);
    puts("liblmx_db_hiredis RESP array PASS");
    return 0;
}

static int ssh_and_curl(void)
{
    if (disk_activity() || libssh2_init(0)) return 2;
    LIBSSH2_SESSION *session = libssh2_session_init();
    if (!session || !libssh2_session_get_blocking(session)) return 3;
    libssh2_session_set_blocking(session, 0);
    if (libssh2_session_get_blocking(session) || libssh2_session_free(session)) return 3;
    printf("libssh2 %s session PASS\n", libssh2_version(0));
    libssh2_exit();

    if (disk_activity() || curl_global_init(CURL_GLOBAL_ALL) != CURLE_OK) return 4;
    puts(curl_version());
    const curl_version_info_data *features = curl_version_info(CURLVERSION_NOW);
    if (!features || !features->libssh_version || !features->ssl_version ||
        !strstr(features->libssh_version, "libssh2") ||
        !strstr(features->ssl_version, "mbedTLS")) return 5;
    CURL *easy = curl_easy_init();
    CURLU *url = curl_url();
    char *host = NULL;
    if (!easy || !url ||
        curl_url_set(url, CURLUPART_URL, "sftp://files.example.invalid/lmx", 0) ||
        curl_url_get(url, CURLUPART_HOST, &host, 0) ||
        strcmp(host, "files.example.invalid") ||
        curl_easy_setopt(easy, CURLOPT_CURLU, url) != CURLE_OK) return 6;
    curl_free(host);
    curl_easy_cleanup(easy);
    curl_url_cleanup(url);
    curl_global_cleanup();
    puts("libcurl SFTP URL PASS");
    return 0;
}

int main(void)
{
    setvbuf(stdout, NULL, _IONBF, 0);
    puts(OpenSSL_version(OPENSSL_VERSION));
    if (disk_activity() || !OPENSSL_init_ssl(0, NULL) || openssl_offline()) return 1;
    puts("OpenSSL memory BIO and hostname checks PASS");
    int rc;
    if ((rc = mbedtls()) || (rc = dns()) || (rc = redis()) || (rc = ssh_and_curl())) {
        printf("FreeDOS network check failed at %d\n", rc);
        return rc;
    }
    puts("FreeDOS Full network libraries PASS");
    return 0;
}
