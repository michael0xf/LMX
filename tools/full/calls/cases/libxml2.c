#include "common.h"
typedef struct _xmlNode *xmlNodePtr;
typedef struct _xmlDoc *xmlDocPtr;
typedef unsigned char xmlChar;
extern xmlDocPtr xmlReadMemory(const char *, int, const char *, const char *, int);
extern xmlNodePtr xmlDocGetRootElement(const xmlDocPtr);
extern xmlChar *xmlNodeGetContent(const struct _xmlNode *);
extern void (*xmlFree)(void *);
extern void xmlFreeDoc(xmlDocPtr);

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
