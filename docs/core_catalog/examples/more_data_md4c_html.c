#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "more_data_md4c_output.h"

int main(void)
{
    const char markdown[] = "Hello **world** & friends.\n";
    more_data_html_buffer output = {{0}, 0};
    assert(md_html(markdown, (MD_SIZE)strlen(markdown), more_data_html_output, &output, 0, 0) == 0);
    assert(strcmp(output.text, "<p>Hello <strong>world</strong> &amp; friends.</p>\n") == 0);
    fputs(output.text, stdout);
    return 0;
}
