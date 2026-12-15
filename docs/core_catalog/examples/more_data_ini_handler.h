#ifndef MORE_DATA_INI_HANDLER_H
#define MORE_DATA_INI_HANDLER_H
#include <stdlib.h>
#include <string.h>
typedef struct { int rate; char name[16]; unsigned fields; } more_data_settings;
static int more_data_ini(void *context, const char *section, const char *key, const char *value)
{
    more_data_settings *settings = context;
    if (strcmp(section, "sensor") != 0) return 0;
    if (strcmp(key, "rate") == 0) settings->rate = atoi(value);
    else if (strcmp(key, "name") == 0 && strlen(value) < sizeof settings->name)
        strcpy(settings->name, value);
    else return 0;
    ++settings->fields; return 1;
}
#endif
