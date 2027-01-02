#include "common.h"
#include "llhttp/include/llhttp.h"

static int count;
static int show(llhttp_t *h, const char *s, size_t n)
{
    fwrite(s, 1, n, stdout);
    putchar(' ');
    return 0;
}
static int done(llhttp_t *h)
{
    count++;
    return 0;
}

int main(void)
{
    const char s[] = "POST /abc HTTP/1.1\r\nHost: example\r\nContent-Length: 3\r\n\r\nxyz";
    llhttp_t h;
    llhttp_settings_t st;
    llhttp_settings_init(&st);
    st.on_url = show;
    st.on_body = show;
    st.on_message_complete = done;
    llhttp_init(&h, HTTP_REQUEST, &st);
    CHECK(!llhttp_execute(&h, s, sizeof s - 1));
    CHECK(!llhttp_finish(&h));
    printf("%d", count);
    return 0;
}
