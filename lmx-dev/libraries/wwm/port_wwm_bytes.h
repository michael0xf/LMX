#ifndef LMX_WWM_BYTES_H
#define LMX_WWM_BYTES_H

#include <stdint.h>
#include <stdio.h>
#include <string.h>

/* The text port handles bytes only. A block may stop partway through a
   UTF-8 character. The caller carries its unfinished prefix to the next
   block in hex. Never pass a partial character to cJSON. */
static int lmx_wwm_hex_read(const char *p, char *out, int room) {
    int n=0;
    if (!p) return -1;
    while (*p) {
        if (n==room || !p[1]) return -1;
        int value=0;
        for (int k=0;k<2;k++) {
            int ch=*p++;
            if (ch>='0' && ch<='9') ch-='0';
            else if (ch>='a' && ch<='f') ch-='a'-10;
            else return -1;
            value=value*16+ch;
        }
        out[n++]=(char)value;
    }
    out[n]=0;
    return n;
}

static void lmx_wwm_hex_write(const char *p,int n,char *out) {
    const char *digits="0123456789abcdef";
    for (int i=0;i<n;i++) {
        unsigned char b=(unsigned char)p[i];
        out[2*i]=digits[b>>4];
        out[2*i+1]=digits[b&15];
    }
    out[2*n]=0;
}

static int lmx_wwm_utf8_prefix(const char *p,int n) {
    const unsigned char *b=(const unsigned char *)p;
    for (int i=0;i<n;) {
        unsigned c=b[i];
        if (!c || (c>=128 && c<194) || c>244) return -1;
        if (c<128) { i++; continue; }
        int width=c<224 ? 2 : c<240 ? 3 : 4;
        for (int j=1;j<width;j++) {
            if (i+j==n) return i;
            unsigned next=b[i+j];
            if (next<128 || next>191) return -1;
            if (j==1 && ((c==224 && next<160) || (c==237 && next>=160) ||
                         (c==240 && next<144) || (c==244 && next>=144))) return -1;
        }
        i+=width;
    }
    return n;
}

/* Ordinary CRC-32, carried as eight lowercase hex digits between calls. */
static void lmx_wwm_crc32(char *hex,const char *data,int n) {
    static const uint32_t nibble[16]={
        0,0x1db71064,0x3b6e20c8,0x26d930ac,0x76dc4190,0x6b6b51f4,0x4db26158,0x5005713c,
        0xedb88320,0xf00f9344,0xd6d6a3e8,0xcb61b38c,0x9b64c2b0,0x86d3d2d4,0xa00ae278,0xbdbdf21c
    };
    uint32_t u=0;
    for (int i=0;i<8;i++) u=u*16+(hex[i]<'a' ? hex[i]-'0' : hex[i]-'a'+10);
    u=~u;
    for (int i=0;i<n;i++) {
        u^=(unsigned char)data[i];
        u=(u>>4)^nibble[u&15];
        u=(u>>4)^nibble[u&15];
    }
    snprintf(hex,9,"%08x",(unsigned)~u);
}

#endif
