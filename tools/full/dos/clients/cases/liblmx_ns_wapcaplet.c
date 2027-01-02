#include "common.h"
#include "libwapcaplet/include/libwapcaplet/libwapcaplet.h"

int main(void)
{
    lwc_string *s, *lower, *other;
    CHECK(!lwc_intern_string("ABC", 3, &s));
    CHECK(!lwc_string_tolower(s, &lower));
    CHECK(!lwc_intern_string("abc", 3, &other));
    printf("%s %d", lwc_string_data(lower), lower == other);
    lwc_string_unref(other);
    lwc_string_unref(lower);
    lwc_string_unref(s);
    return 0;
}
