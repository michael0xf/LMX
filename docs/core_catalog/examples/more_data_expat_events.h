#ifndef MORE_DATA_EXPAT_EVENTS_H
#define MORE_DATA_EXPAT_EVENTS_H
#include <assert.h>
#include <string.h>
#include <expat.h>
typedef struct { unsigned starts, depth; size_t used; char text[16]; } more_data_xml_events;
static void XMLCALL more_data_xml_start(void *context, const XML_Char *name, const XML_Char **attributes)
{ more_data_xml_events *events = context; (void)name; (void)attributes; ++events->starts; ++events->depth; }
static void XMLCALL more_data_xml_end(void *context, const XML_Char *name)
{ more_data_xml_events *events = context; (void)name; assert(events->depth > 0); --events->depth; }
static void XMLCALL more_data_xml_text(void *context, const XML_Char *text, int size)
{ more_data_xml_events *events = context; assert(size >= 0 && (size_t)size < sizeof events->text - events->used); memcpy(events->text + events->used, text, (size_t)size); events->used += (size_t)size; events->text[events->used] = 0; }
#endif
