#ifndef LMX_DOS_RASTER_H
#define LMX_DOS_RASTER_H

#include <string.h>

/* All BIOS offsets below are bytes. VBE structures have no host ABI padding. */
typedef unsigned char Byte;
typedef struct {
    unsigned code, w, h, pitch, bytes;
    unsigned window, base, step, span;
    Byte rgb[16][4];
} Mode;

static unsigned word(const Byte *p) { return p[0] | (p[1]<<8); }

/* VGA order. Match Commander's dark blue. */
static const Byte palette[16][3] = {
    {0,0,0},{1,1,128},{0,170,0},{0,170,170},
    {170,0,0},{170,0,170},{170,85,0},{170,170,170},
    {85,85,85},{85,85,255},{85,255,85},{85,255,255},
    {255,85,85},{255,85,255},{255,255,85},{255,255,255}
};

/* Accepted layouts deliberately fit the same small scratch scan line. */
static int describe(Mode *m, unsigned code, const Byte *info) {
    unsigned bpp=info[25], attrs=word(info);
    memset(m,0,sizeof *m);
    m->code=code;
    m->w=word(info+18);
    m->h=word(info+20);
    m->pitch=word(info+16);
    m->bytes=(bpp+7)/8;
    if ((attrs&0x59)!=0x19 || info[24]!=1 || m->pitch<m->w*m->bytes)
        return 0; /* hardware supported, colour, graphics, banked, one plane */
    if (!(m->w==640 && m->h==480) && !(m->w==800 && (m->h==600 || m->h==480)))
        return 0;
    m->step=word(info+4)*1024u;
    m->span=word(info+6)*1024u;
    if (!m->step || m->step>m->span || m->span>65536u) return 0;
    if ((info[2]&5)!=5) m->window=1;
    if ((info[2+m->window]&5)!=5) return 0;
    m->base=word(info+8+2*m->window)*16u;
    if (m->base<0xa0000 || m->base+m->span>0xc0000) return 0;
    if (bpp==8) return info[27]==4; /* packed pixels */
    if (info[27]!=6 || (bpp!=15 && bpp!=16 && bpp!=24 && bpp!=32)) return 0;
    unsigned used=0;
    for (unsigned c=0;c<3;++c) {
        unsigned bits=info[31+2*c], shift=info[32+2*c];
        if (!bits || bits>8 || shift+bits>m->bytes*8) return 0;
        unsigned max=(1u<<bits)-1;
        if (used & (max<<shift)) return 0;
        used|=max<<shift;
        for (unsigned i=0;i<16;++i) {
            unsigned packed=((palette[i][c]*max+127)/255)<<shift;
            for (unsigned b=0;b<m->bytes;++b) m->rgb[i][b]|=(Byte)(packed>>(8*b));
        }
    }
    return 1;
}

/* Prefer the requested resolution, then 800x600, 800x480, 640x480.
   Within a size prefer fewer bytes per pixel. */
static unsigned rank_mode(const Mode *m, unsigned w, unsigned h) {
    unsigned rank=m->w==w && m->h==h ? 0 : m->w==640 ? 3 : m->h==480 ? 2 : 1;
    return rank*8+m->bytes;
}

/* BIOS 4F05 takes a bank index in granularity units, not window lengths.
   Keep the current window across rows. Split even inside a 24-bit pixel. */
typedef struct { unsigned start, end; } Bank;
static unsigned part(const Mode *m, Bank *bank, unsigned pos, unsigned count) {
    if (pos<bank->start || pos>=bank->end) {
        bank->start=(pos/m->step)*m->step;
        bank->end=bank->start+m->span;
    }
    return count<bank->end-pos ? count : bank->end-pos;
}

static const Byte *vbe_row(const Mode *m, const Byte *src, Byte *line) {
    if (m->bytes==1) return src;
    Byte *p=line;
    for (unsigned x=0;x<m->w;++x) {
        memcpy(p,m->rgb[src[x]&15],m->bytes);
        p+=m->bytes;
    }
    return line;
}

/* Convert 16 scan lines at once. Each byte in a 32-bit accumulator belongs
   to a different VGA plane. Eight shifts move the left pixel to bit 7. */
typedef Byte Planes[4][80*16];
static void vga_strip(const Byte *src, Planes planes) {
    static const unsigned spread[16]={
        0,1,0x100,0x101,0x10000,0x10001,0x10100,0x10101,
        0x1000000,0x1000001,0x1000100,0x1000101,
        0x1010000,0x1010001,0x1010100,0x1010101
    };
    for (unsigned x=0;x<80*16;++x) {
        unsigned bits=0;
        for (unsigned i=0;i<8;++i) bits=(bits<<1)|spread[*src++&15];
        for (unsigned p=0;p<4;++p) planes[p][x]=(Byte)(bits>>(p*8));
    }
}
#endif
