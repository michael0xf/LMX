#include "common.h"
#include "libyaml/include/yaml.h"

int main(void)
{
    yaml_parser_t p;
    yaml_event_t e;
    CHECK(yaml_parser_initialize(&p));
    yaml_parser_set_input_string(&p, (const unsigned char *)"k: 42\n", 6);
    for (int i = 0; i < 12; i++) {
        CHECK(yaml_parser_parse(&p, &e));
        int type = e.type;
        printf("%d", type);
        yaml_event_delete(&e);
        if (type == 2)
            break;
    }
    yaml_parser_delete(&p);
    return 0;
}
