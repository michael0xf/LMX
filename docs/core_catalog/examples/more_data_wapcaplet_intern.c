#include <assert.h>
#include <stdio.h>
#include <stdbool.h>
#include <libwapcaplet/libwapcaplet.h>

int main(void)
{
    lwc_string *first, *again, *upper;
    bool equal = false;
    assert(lwc_intern_string("color", 5, &first) == lwc_error_ok);
    assert(lwc_intern_string("color", 5, &again) == lwc_error_ok);
    assert(lwc_intern_string("COLOR", 5, &upper) == lwc_error_ok);
    assert(first == again);
    assert(lwc_string_caseless_isequal(first, upper, &equal) == lwc_error_ok && equal);
    lwc_string_unref(first);
    lwc_string_unref(again);
    lwc_string_unref(upper);
    puts("shared name: color; case-insensitive match");
    return 0;
}
