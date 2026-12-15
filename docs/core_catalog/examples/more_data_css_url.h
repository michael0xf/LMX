#ifndef MORE_DATA_CSS_URL_H
#define MORE_DATA_CSS_URL_H
#include <libcss/libcss.h>
static css_error more_data_css_url(void *context, const char *base, lwc_string *relative, lwc_string **absolute)
{
    (void)context; (void)base;
    *absolute = lwc_string_ref(relative);
    return CSS_OK;
}
#endif
