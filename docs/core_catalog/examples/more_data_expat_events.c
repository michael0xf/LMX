#include <assert.h>
#include <stdio.h>
#include "more_data_expat_events.h"

int main(void)
{
    XML_Parser parser = XML_ParserCreate(NULL);
    more_data_xml_events events = {0, 0, 0, {0}};
    assert(parser != NULL);
    XML_SetUserData(parser, &events);
    XML_SetElementHandler(parser, more_data_xml_start, more_data_xml_end);
    XML_SetCharacterDataHandler(parser, more_data_xml_text);
    assert(XML_Parse(parser, "<root><value>4", 14, XML_FALSE) == XML_STATUS_OK);
    assert(XML_Parse(parser, "2</value></root>", 16, XML_TRUE) == XML_STATUS_OK);
    assert(events.starts == 2 && events.depth == 0 && strcmp(events.text, "42") == 0);
    XML_ParserFree(parser);
    puts("Expat: 2 elements, text 42");
    return 0;
}
