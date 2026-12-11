#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "yaml.h"

int main(void)
{
    const unsigned char input[] = "- red\n- blue\n";
    yaml_parser_t parser;
    yaml_document_t document;
    yaml_node_t *root, *first, *second;
    assert(yaml_parser_initialize(&parser));
    yaml_parser_set_input_string(&parser, input, sizeof input - 1);
    assert(yaml_parser_load(&parser, &document));
    root = yaml_document_get_root_node(&document);
    assert(root != NULL && root->type == YAML_SEQUENCE_NODE);
    assert(root->data.sequence.items.top - root->data.sequence.items.start == 2);
    first = yaml_document_get_node(&document, root->data.sequence.items.start[0]);
    second = yaml_document_get_node(&document, root->data.sequence.items.start[1]);
    assert(first->type == YAML_SCALAR_NODE && second->type == YAML_SCALAR_NODE);
    assert(strcmp((const char *)first->data.scalar.value, "red") == 0);
    assert(strcmp((const char *)second->data.scalar.value, "blue") == 0);
    yaml_document_delete(&document);
    yaml_parser_delete(&parser);
    puts("YAML colors: red, blue");
    return 0;
}
