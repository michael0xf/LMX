#include <assert.h>
#include <stdio.h>
#include "ares.h"
#include "ares_dns_record.h"
#include <string.h>

int main(void) {
    assert(ares_library_init(ARES_LIB_INIT_ALL) == ARES_SUCCESS);
    ares_dns_record_t *query = NULL, *parsed = NULL;
    assert(ares_dns_record_create(&query, 0x1234, ARES_FLAG_RD, ARES_OPCODE_QUERY, ARES_RCODE_NOERROR) == ARES_SUCCESS);
    assert(ares_dns_record_query_add(query, "sensor.local", ARES_REC_TYPE_A, ARES_CLASS_IN) == ARES_SUCCESS);
    unsigned char *wire = NULL;
    size_t size = 0;
    assert(ares_dns_write(query, &wire, &size) == ARES_SUCCESS && size > 12);
    assert(ares_dns_parse(wire, size, 0, &parsed) == ARES_SUCCESS);
    assert(ares_dns_record_get_id(parsed) == 0x1234 && ares_dns_record_query_cnt(parsed) == 1);
    const char *name = NULL;
    ares_dns_rec_type_t type;
    ares_dns_class_t category;
    assert(ares_dns_record_query_get(parsed, 0, &name, &type, &category) == ARES_SUCCESS);
    assert(strcmp(name, "sensor.local") == 0 && type == ARES_REC_TYPE_A && category == ARES_CLASS_IN);
    ares_dns_record_destroy(parsed);
    ares_free_string(wire);
    ares_dns_record_destroy(query);
    ares_library_cleanup();
    puts("DNS: sensor.local A IN, ID = 0x1234");
    return 0;
}
