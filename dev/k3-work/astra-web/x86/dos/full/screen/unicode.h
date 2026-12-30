#ifndef LMX_DOS_UNICODE_H
#define LMX_DOS_UNICODE_H
/* No CRT locale conversion: these are the original L2 UTF-8 byte strings. */
size_t nc_decode(NcRune *ch,const char *s,size_t available,mbstate_t *state) {
    (void)state;
    if (!s || !available) return (size_t)-1;
    unsigned char c=*s;
    if (c<128) { *ch=c; return c!=0; }
    if (c<0xc2 || c>0xf4) return (size_t)-1;
    unsigned n=c<0xe0?2:c<0xf0?3:4;
    if (n>available) return (size_t)-2;
    unsigned u=c&(127u>>n);
    for (unsigned i=1;i<n;i++) {
        unsigned char part=s[i];
        if ((part&192)!=128) return (size_t)-1;
        u=u*64+(part&63);
    }
    if ((n==3 && u<2048) || (n==4 && u<65536) ||
        (u>=0xd800 && u<=0xdfff) || u>0x10ffff) return (size_t)-1;
    *ch=u;
    return n;
}
size_t nc_encode(char *s,NcRune u,mbstate_t *state) {
    (void)state;
    if (u>=0x110000 || (u>=0xd800 && u<=0xdfff)) return (size_t)-1;
    if (u<128) { s[0]=u; return 1; }
    unsigned n=u<2048?2:u<65536?3:4;
    for (unsigned i=n-1;i>0;i--) { s[i]=(char)(128|(u&63)); u>>=6; }
    s[0]=(char)((n==2?0xc0:n==3?0xe0:0xf0)|u);
    return n;
}
int nc_width(NcRune ch) {
    if (ch<32 || (ch>=127 && ch<160) || ch>0x10ffff) return -1;
    if ((ch>=0x300 && ch<=0x36f) || (ch>=0x1ab0 && ch<=0x1aff) ||
        (ch>=0x1dc0 && ch<=0x1dff) || (ch>=0x200b && ch<=0x200f) ||
        (ch>=0x202a && ch<=0x202e) || (ch>=0x2060 && ch<=0x206f) ||
        (ch>=0xfe00 && ch<=0xfe0f) || ch==0xfeff) return 0;
    if ((ch>=0x1100 && ch<=0x115f) || (ch>=0x2e80 && ch<=0xa4cf) ||
        (ch>=0xac00 && ch<=0xd7a3) || (ch>=0xf900 && ch<=0xfaff) ||
        (ch>=0xff01 && ch<=0xff60) || (ch>=0x20000 && ch<0x40000)) return 2;
    return 1;
}
NcRune nc_lower(NcRune ch) {
    if ((ch>='A' && ch<='Z') || (ch>=0xc0 && ch<=0xde && ch!=0xd7) ||
        (ch>=0x391 && ch<=0x3ab && ch!=0x3a2) || (ch>=0x410 && ch<0x430)) return ch+32;
    if (ch>=0x400 && ch<0x410) return ch+80;
    return ch==0x178?0xff:ch;
}
NcRune nc_upper(NcRune ch) {
    if ((ch>='a' && ch<='z') || (ch>=0xe0 && ch<=0xfe && ch!=0xf7) ||
        (ch>=0x3b1 && ch<=0x3cb && ch!=0x3c2) || (ch>=0x430 && ch<0x450)) return ch-32;
    if (ch>=0x450 && ch<0x460) return ch-80;
    if (ch==0x3c2) return 0x3a3;
    return ch==0xff?0x178:ch;
}
int iswalnum(wint_t ch) {
    return (ch>='0' && ch<='9') || nc_upper(ch)!=nc_lower(ch) ||
        ch==0xdf || (ch>=0x100 && ch<=0x24f) ||
        (ch>=0x460 && ch<=0x52f) || (ch>=0x4e00 && ch<0xa000);
}
/* C-only IDE and terminal-keyboard helpers expect the wchar.h names. */
int wcwidth(wchar_t ch) { return nc_width(ch); }
size_t mbrtowc(wchar_t *ch,const char *s,size_t available,mbstate_t *state) {
    if (!s) return 0;
    NcRune u;
    size_t n=nc_decode(&u,s,available,state);
    if (n<=4 && ch) *ch=u<=65535?(wchar_t)u:'?';
    return n;
}
#endif
