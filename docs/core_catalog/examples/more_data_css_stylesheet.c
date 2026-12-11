#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "more_data_css_url.h"

int main(void)
{
    const char text[] = "h1 { color: red; font-size: 20px; }";
    css_stylesheet_params options = {0};
    css_stylesheet *sheet;
    css_select_ctx *context;
    css_error status;
    size_t before, after;
    uint32_t count;
    options.params_version = CSS_STYLESHEET_PARAMS_VERSION_1;
    options.level = CSS_LEVEL_21; options.charset = "UTF-8";
    options.url = "fixture.css"; options.resolve = more_data_css_url;
    assert(css_stylesheet_create(&options, &sheet) == CSS_OK);
    assert(css_stylesheet_size(sheet, &before) == CSS_OK);
    status = css_stylesheet_append_data(sheet, (const uint8_t *)text, strlen(text));
    assert(status == CSS_OK || status == CSS_NEEDDATA);
    assert(css_stylesheet_data_done(sheet) == CSS_OK);
    assert(css_stylesheet_size(sheet, &after) == CSS_OK && after > before);
    assert(css_select_ctx_create(&context) == CSS_OK);
    assert(css_select_ctx_append_sheet(context, sheet, CSS_ORIGIN_AUTHOR, NULL) == CSS_OK);
    assert(css_select_ctx_count_sheets(context, &count) == CSS_OK && count == 1);
    assert(css_select_ctx_remove_sheet(context, sheet) == CSS_OK);
    assert(css_select_ctx_count_sheets(context, &count) == CSS_OK && count == 0);
    assert(css_select_ctx_destroy(context) == CSS_OK);
    assert(css_stylesheet_destroy(sheet) == CSS_OK);
    puts("CSS rule parsed; cascade sheet count: 1 -> 0");
    return 0;
}
