#include <assert.h>
#include <stdio.h>
#include "ini.h"
#include "more_data_ini_handler.h"

int main(void)
{
    more_data_settings settings = {0, {0}, 0};
    assert(ini_parse_string("[sensor]\nname=north\nrate=42\n", more_data_ini, &settings) == 0);
    assert(settings.rate == 42 && strcmp(settings.name, "north") == 0 && settings.fields == 2);
    assert(ini_parse_string("[sensor]\ninvalid\n", more_data_ini, &settings) == 2);
    puts("INI sensor north: rate 42; invalid line 2");
    return 0;
}
