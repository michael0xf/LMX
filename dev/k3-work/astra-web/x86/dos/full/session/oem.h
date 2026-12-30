#ifndef LMX_DOS_SESSION_OEM_H
#define LMX_DOS_SESSION_OEM_H
#include "../screen/font.h"

/* Only COMSPEC sees OEM text. Reuse the keyboard code pages, including
   their default when the DOS system has no active code page service. */
static const unsigned short *nc_dos_oem(void) {
    __dpmi_regs r={0};
    r.x.ax=0x6601;
    return !__dpmi_int(0x21,&r) && !(r.x.flags&1) && r.x.bx==866 ? cp866 : cp437;
}
static int nc_dos_tail(const unsigned short *page,char *out,size_t cap,const char *utf8) {
    size_t left=strlen(utf8);
    while (left) {
        if (cap<2) { errno=E2BIG; return 0; }
        NcRune rune;
        size_t n=nc_decode(&rune,utf8,left,NULL);
        if (!n || n>left) { errno=EILSEQ; return 0; }
        if (rune<128) *out++=(char)rune;
        else {
            int i=0;
            while (i<128 && page[i]!=rune) ++i;
            /* '?' would silently turn an unrepresentable name into a glob. */
            if (i==128) { errno=EILSEQ; return 0; }
            *out++=(char)(128+i);
        }
        utf8+=n; left-=n; cap--;
    }
    *out=0;
    return 1;
}
static int nc_dos_text_read(int fd,const unsigned short *page,char *dst,int cap) {
    unsigned char buf[2048];
    int count=cap/3;
    if (count>=(int)sizeof buf) count=sizeof buf;
    if (!count) count=1;
    int n=read(fd,buf,count);
    if (n<=0) return n;
    int used=0;
    for (int i=0;i<n;i++) {
        if (buf[i]<128) dst[used++]=buf[i];
        else {
            char encoded[4];
            int size=(int)nc_encode(encoded,page[buf[i]-128],NULL);
            if (size<1 || size>cap-used) { errno=E2BIG; return -1; }
            memcpy(dst+used,encoded,size);
            used+=size;
        }
    }
    return used;
}
#endif
