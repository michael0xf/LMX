/* Link with the same Expat objects as Commander (tables/build.sh).
   Include the native, jsmn and expat/lib directories. */
#include <port_xml_tree.h>
#include <assert.h>

int main(void) {
    char sample[] = "\xef\xbb\xbf<?xml version=\"1.0\"?>\r\n"
                    "<каталог xmlns:p='urn:test'>\r\n"
                    "  <p:товар\n   имя = 'Чай' n=\"\">15 &amp; 20<![CDATA[<x>]]>end</p:товар>\n"
                    "  <акция/>\n</каталог>";
    int bad;
    char *why;
    NcJt *t = nc_xt_parse(sample, (int)strlen(sample), &bad, &why);
    assert(t && !why && bad == -1 && t->count == 9);
    assert(t->rows[0].end == (int)strlen(sample));
    assert(t->rows[0].next == 9 && t->rows[2].next == 8);
    assert(!strcmp(nc_xt_label(t, 2), "<p:товар>"));
    assert(!strcmp(nc_xt_label(t, 3), "@имя = 'Чай'"));
    assert(sample + t->rows[3].value == strstr(sample, "Чай"));
    assert(!strcmp(nc_xt_label(t, 4), "@n=\"\""));
    assert(!strcmp(nc_xt_label(t, 5), "# 15 &amp; 20"));
    assert(!strcmp(nc_xt_label(t, 6), "<![CDATA[<x>]]>"));
    assert(!strcmp(nc_xt_label(t, 7), "# end"));
    assert(t->rows[8].parent == 0 && t->rows[8].depth == 1);
    assert(sample + t->rows[8].end == strstr(sample, "\n</каталог>"));
    nc_jt_free(t);

    char mismatch[] = "<прайс>\r\n  <товар>10</цена>\r\n</прайс>";
    assert(!nc_xt_parse(mismatch, (int)strlen(mismatch), &bad, &why));
    assert(why && mismatch + bad == strstr(mismatch, "цена"));
    char dtd[] = "<!DOCTYPE r SYSTEM 'file:///ignored'><r/>";
    assert(!nc_xt_parse(dtd, (int)strlen(dtd), &bad, &why));
    assert(why && strstr(why, "DOCTYPE"));
    char nested[4096];
    int pos = 0;
    for (int i = 0; i < 512; ++i) { memcpy(nested+pos, "<x>", 3); pos += 3; }
    memcpy(nested+pos, "<x/>", 4);
    assert(!nc_xt_parse(nested, pos+4, &bad, &why));
    assert(why && strstr(why, "512"));
    for (int i = 0; i < 512; ++i) { memcpy(nested+pos, "</x>", 4); pos += 4; }
    t = nc_xt_parse(nested, pos, &bad, &why);
    assert(t && t->count == 512 && t->rows[0].next == 512);
    nc_jt_free(t);

    /* The two visitors share the same row layout and release path. */
    t = nc_jt_parse("[42]", 4, &bad);
    assert(t && !strcmp(nc_jt_label(t, 1), "[0] 42"));
    nc_jt_free(t);
    puts("PASS XML navigator, ranges, folding, UTF-8, CDATA, depth and DTD");
    return 0;
}
