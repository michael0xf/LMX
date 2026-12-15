#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "gumbo.h"

int main(void)
{
    GumboOutput *output = gumbo_parse("<p id='notice'>A&amp;B</p>");
    GumboNode *body, *paragraph, *text;
    GumboAttribute *id;
    assert(output != NULL && output->root->v.element.tag == GUMBO_TAG_HTML);
    body = output->root->v.element.children.data[1];
    paragraph = body->v.element.children.data[0];
    text = paragraph->v.element.children.data[0];
    assert(body->v.element.tag == GUMBO_TAG_BODY && paragraph->v.element.tag == GUMBO_TAG_P);
    id = gumbo_get_attribute(&paragraph->v.element.attributes, "id");
    assert(id != NULL && strcmp(id->value, "notice") == 0);
    assert(text->type == GUMBO_NODE_TEXT && strcmp(text->v.text.text, "A&B") == 0);
    gumbo_destroy_output(&kGumboDefaultOptions, output);
    puts("paragraph notice: A&B");
    return 0;
}
