#include "common.h"
#include "mbedtls/x509.h"

int main(void)
{
    char buf[64];
    mbedtls_asn1_named_data *name = NULL;
    CHECK(!mbedtls_x509_string_to_names(&name, "CN=files.example.invalid"));
    CHECK(mbedtls_x509_dn_gets(buf, sizeof buf, name) > 0);
    printf("%s", buf);
    mbedtls_asn1_free_named_data_list(&name);
    return 0;
}
