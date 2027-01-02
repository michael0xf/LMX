/* Offline FreeDOS exercise of the XML parsers and the APR single-process ABI. */
#include <stdio.h>
#include <string.h>
#include <apr_atomic.h>
#include <apr_general.h>
#include <apr_hash.h>
#include <apr_strings.h>
#include <apr_uri.h>
#include <apr_xml.h>
#include <libxml/parser.h>
#include <libxml/xpath.h>

static const char xml[] = "<box><value>198</value></box>";

static int xpath(void)
{
    xmlDocPtr doc = xmlReadMemory(xml, sizeof xml - 1, "test.xml", NULL, XML_PARSE_NONET);
    xmlXPathContextPtr ctx = doc ? xmlXPathNewContext(doc) : NULL;
    xmlXPathObjectPtr value = ctx ? xmlXPathEvalExpression(BAD_CAST "number(/box/value)", ctx) : NULL;
    if (!value || value->type != XPATH_NUMBER || value->floatval != 198) return 1;
    xmlXPathFreeObject(value);
    xmlXPathFreeContext(ctx);
    xmlFreeDoc(doc);
    xmlCleanupParser();
    puts("libxml2 XPath PASS");
    return 0;
}

static int apr_test(void)
{
    apr_pool_t *pool = NULL;
    if (apr_initialize() || apr_pool_create(&pool, NULL) != APR_SUCCESS) return 2;
    apr_hash_t *map = apr_hash_make(pool);
    if (!map) return 3;
    apr_hash_set(map, "key", APR_HASH_KEY_STRING, apr_psprintf(pool, "%d", 198));
    const char *value = apr_hash_get(map, "key", APR_HASH_KEY_STRING);
    if (!value || strcmp(value, "198")) return 4;
    volatile apr_uint64_t a = 167;
    volatile apr_uint32_t b = 173;
    if (apr_atomic_add64(&a, 31) != 167 || apr_atomic_read64(&a) != 198 ||
        apr_atomic_add32(&b, 25) != 173 || apr_atomic_read32(&b) != 198) return 5;
    puts("libapr-1 pool, hash and integer operations PASS");
    apr_uri_t uri;
    if (apr_uri_parse(pool, "https://site.example.invalid:8443/lmx", &uri) != APR_SUCCESS ||
        !uri.hostname || strcmp(uri.hostname, "site.example.invalid") ||
        uri.port != 8443 || !uri.path || strcmp(uri.path, "/lmx")) return 6;
    apr_xml_parser *parser = apr_xml_parser_create(pool);
    apr_xml_doc *doc = NULL;
    if (!parser || apr_xml_parser_feed(parser, xml, sizeof xml - 1) != APR_SUCCESS ||
        apr_xml_parser_done(parser, &doc) != APR_SUCCESS || !doc || !doc->root ||
        !doc->root->first_child || strcmp(doc->root->first_child->name, "value") ||
        !doc->root->first_child->first_cdata.first ||
        strcmp(doc->root->first_child->first_cdata.first->text, "198")) return 7;
    apr_pool_destroy(pool);
    apr_terminate();
    puts("libaprutil-1 URI and Expat PASS");
    return 0;
}

int main(void)
{
    setvbuf(stdout, NULL, _IONBF, 0);
    int rc = xpath();
    if (!rc) rc = apr_test();
    if (rc) printf("FreeDOS XML and APR check failed at %d\n", rc);
    return rc;
}
