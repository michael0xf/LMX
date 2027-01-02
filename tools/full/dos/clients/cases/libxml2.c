#include "common.h"
#include "libxml/parser.h"

int main(void)
{
    const char xml[] = "<d><n>А &amp; B</n></d>";
    xmlDocPtr d = xmlReadMemory(xml, sizeof xml - 1, NULL, NULL, 0);
    CHECK(d);
    xmlChar *text = xmlNodeGetContent(xmlDocGetRootElement(d));
    CHECK(text);
    printf("%s", (const char *)text);
    xmlFree(text);
    xmlFreeDoc(d);
    return 0;
}
