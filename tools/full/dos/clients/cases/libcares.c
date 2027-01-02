#include "common.h"
#include "ares.h"

int main(void)
{
    ares_dns_record_t *q = NULL, *p = NULL;
    const char *host = NULL;
    ares_dns_rec_type_t type;
    ares_dns_class_t cls;
    unsigned char *wire = NULL;
    size_t n;
    CHECK(!ares_library_init(ARES_LIB_INIT_ALL));
    CHECK(!ares_dns_record_create(&q, 1234, ARES_FLAG_RD, ARES_OPCODE_QUERY, ARES_RCODE_NOERROR));
    CHECK(
        !ares_dns_record_query_add(q, "files.example.invalid", ARES_REC_TYPE_AAAA, ARES_CLASS_IN));
    CHECK(!ares_dns_write(q, &wire, &n));
    CHECK(!ares_dns_parse(wire, n, 0, &p));
    CHECK(!ares_dns_record_query_get(p, 0, &host, &type, &cls));
    CHECK(type == ARES_REC_TYPE_AAAA && cls == ARES_CLASS_IN);
    printf("%d %s", ares_dns_record_get_id(p), host);
    ares_free_string(wire);
    ares_dns_record_destroy(q);
    ares_dns_record_destroy(p);
    ares_library_cleanup();
    return 0;
}
