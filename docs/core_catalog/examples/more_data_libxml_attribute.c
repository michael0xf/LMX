#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <libxml/parser.h>
#include <libxml/tree.h>

int main(void)
{
    const char input[] = "<sensor rate='42'/>";
    xmlDoc *document = xmlReadMemory(input, (int)strlen(input), "sensor.xml", NULL, XML_PARSE_NONET);
    xmlNode *root;
    xmlChar *rate;
    assert(document != NULL);
    root = xmlDocGetRootElement(document);
    assert(root != NULL && xmlStrEqual(root->name, (const xmlChar *)"sensor"));
    rate = xmlGetProp(root, (const xmlChar *)"rate");
    assert(rate != NULL && xmlStrEqual(rate, (const xmlChar *)"42"));
    xmlFree(rate); xmlFreeDoc(document);
    puts("XML sensor rate: 42");
    return 0;
}
