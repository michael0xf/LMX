#ifndef NC_PORT_KEYBOARD_UTF_H
#define NC_PORT_KEYBOARD_UTF_H
/* Layout literals and soft-key events are UTF-8, even when the host's
   console locale is different. Advance at least one byte on malformed input. */
static uint32_t nc_map_step(const char **next) {
    const unsigned char *p=(const unsigned char *)*next;
    unsigned first=*p;
    if (!first) return 0;
    ++*next;
    if (first<128) return first;
    if (first<194 || first>244) return 0xfffd;
    int n=first<224?2:first<240?3:4;
    unsigned u=first & (127u>>n);
    for (int j=1;j<n;j++) {
        if ((p[j]&192)!=128) return 0xfffd;
        u=(u<<6)|(p[j]&63);
    }
    if ((n==3 && u<2048) || (n==4 && u<65536) ||
        (u>=0xd800 && u<=0xdfff) || u>0x10ffff) return 0xfffd;
    *next+=n-1;
    return u;
}
static char *nc_map_write(uint32_t u,char *out) {
    if (u<128) { *out++=(char)u; return out; }
    if (u>0x10ffff || (u>=0xd800 && u<=0xdfff)) u=0xfffd;
    int n=u<2048?2:u<65536?3:4;
    for (int j=n-1;j>0;j--) {
        out[j]=(char)(128|(u&63));
        u>>=6;
    }
    *out=(char)((n==2?192:n==3?224:240)|u);
    return out+n;
}
#endif
