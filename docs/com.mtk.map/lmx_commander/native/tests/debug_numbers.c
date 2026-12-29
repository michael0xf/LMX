/* cc -std=c99 tests/debug_numbers.c -lm -o /tmp/debug_numbers */
#include "../port_ide_numbers.h"
#include <assert.h>

#define CELL(kind, text, expected, type, value) do { \
    assert(nc_num_parse(kind, text, &n)); \
    assert(!strcmp(nc_num_kind(&n), expected)); \
    assert(*(type *)nc_num_data(&n) == (value)); \
} while (0)
#define BAD(kind, text) assert(!nc_num_parse(kind, text, &n))
#define SHIFT(kind, text, step, sign, expected) do { \
    assert(nc_num_shift(kind, text, step, sign, out, sizeof(out))); \
    assert(!strcmp(out, expected)); \
} while (0)

int main(void) {
    NcEditNumber n;
    char out[128];
    CELL("char", "'A'", "char", char, 'A');
    CELL("char", "','", "char", char, ',');
    CELL("char", "'\\n'", "char", char, '\n');
    CELL("char", "'\\''", "char", char, '\'');
    CELL("char", "'\\\\'", "char", char, '\\');
    CELL("char", "'\\377'", "char", char, (char)255);
    CELL("char", "'\\000'", "char", char, 0);
    CELL("int8_t", "-128", "int8_t", int8_t, INT8_MIN);
    CELL("uint16_t", "65535U", "uint16_t", uint16_t, UINT16_MAX);
    CELL("uint", "4294967295U", "uint", unsigned, 4294967295U);
    CELL("long", "-22L", "long", long, -22L);
    CELL("longlong", "-9223372036854775808LL", "longlong", long long, LLONG_MIN);
    CELL("size_t", "256U", "size_t", size_t, 256);
    CELL("float", "0.1f", "float", float, 0.1f);
    CELL("double", "5e-324", "double", double, 5e-324);
    CELL("ldouble", "0.8L", "ldouble", long double, 0.8L);
    CELL(NULL, "300", "int", int, 300);
    CELL(NULL, "0,05", "double", double, 0.05);
    CELL("", "-.25", "double", double, -0.25);
    CELL("", "0x1.fp3", "double", double, 15.5);
    CELL("", "2147483648", "longlong", long long, 2147483648LL);
    CELL(NULL, "18446744073709551615ULL", "ulonglong", unsigned long long, ULLONG_MAX);
    BAD("uint", "-1"); BAD("int", "1.5"); BAD("uchar", "256");
    BAD("float", "1e99"); BAD("double", "1e-9999");
    BAD("char", "'\\400'"); BAD("char", "'ab'"); BAD("char", "'\\x'");
    BAD("int", "123garbage"); BAD("double", "0,5"); BAD("@int", "1");
    BAD(NULL, "inf"); BAD(NULL, "NaN"); BAD(NULL, " 1"); BAD(NULL, "1 ");
    BAD(NULL, ""); BAD(NULL, "."); BAD(NULL, "1.2.3"); BAD(NULL, "1e");
    BAD(NULL, "18446744073709551616"); BAD(NULL, "-9223372036854775809");
    assert(nc_num_step("0,05") && nc_num_step("1") && !nc_num_step("-1") && !nc_num_step("0"));
    SHIFT("double","0.75","0,05",1,"0.8");
    SHIFT("float","0.8f","0.05",-1,"0.75");
    SHIFT("char","'A'","235",1,"300");
    SHIFT("uint","0U","1",-1,"-1");
    SHIFT("int","-1","1",1,"0");
    SHIFT("longlong","-9223372036854775808LL","1",1,"-9223372036854775807");
    SHIFT("ulonglong","18446744073709551615U","1",-1,"18446744073709551614");
    assert(!nc_num_shift("longlong","-9223372036854775808","1",-1,out,sizeof(out)));
    assert(!nc_num_shift("ulonglong","18446744073709551615U","1",1,out,sizeof(out)));
    assert(!nc_num_shift("int","0","-1",1,out,sizeof(out)));
    assert(!nc_num_shift("int","0","1",0,out,sizeof(out)));
    assert(!nc_num_shift("int","9","1",1,out,2));
    nc_num_show("char", "'A'", out, sizeof(out));
    assert(!strcmp(out,"65"));
    nc_num_show("float", "0.1f", out, sizeof(out));
    assert(!strcmp(out,"0.1"));
    nc_num_show("char", "'A'", out, 2);
    assert(!*out);
    puts("PASS IDE numeric cells, seen TYPE, fresh values, wheel and limits");
    return 0;
}
