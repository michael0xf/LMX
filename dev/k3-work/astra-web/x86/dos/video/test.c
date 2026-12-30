/* Portable math tests. DJGPP also verifies BIOS mode switches and video memory. */
#include <assert.h>
#include <stdio.h>
#include "raster.h"

static void putword(Byte *p, unsigned value) {
    p[0]=(Byte)value;
    p[1]=(Byte)(value>>8);
}

static void raster_test(void) {
    Byte info[256]={0};
    putword(info,0x1b);
    info[2]=3; /* A is read-only, write through B */
    info[3]=5;
    putword(info+4,4);
    putword(info+6,64);
    putword(info+10,0xa000);
    putword(info+16,832);
    putword(info+18,800);
    putword(info+20,480);
    info[24]=1;
    info[25]=8;
    info[27]=4;
    Mode m,a;
    assert(describe(&m,0x168,info));
    assert(m.window==1 && m.base==0xa0000 && m.pitch==832);
    putword(info+20,600);
    assert(describe(&a,0x103,info));
    assert(rank_mode(&a,0,0)<rank_mode(&m,0,0));
    assert(rank_mode(&a,800,480)>rank_mode(&m,800,480));
    Bank bank={0,0};
    assert(part(&m,&bank,0,800)==800 && bank.start==0);
    assert(part(&m,&bank,65530,800)==6);
    assert(part(&m,&bank,65536,794)==794 && bank.start/m.step==16);
    assert(part(&m,&bank,65536+832,800)==800 && bank.start/m.step==16);
    assert(part(&m,&bank,176999,800)==800 && bank.start/m.step==43);
    assert(part(&m,&bank,0,500)==500 && bank.start==0);
    info[0]|=64;
    assert(!describe(&m,0x103,info)); /* linear framebuffer only */
    info[0]&=~64;
    info[3]=3;
    assert(!describe(&m,0x103,info)); /* no writable window */
    info[3]=5;
    info[4]=0;
    assert(!describe(&m,0x103,info));
    info[4]=32;
    info[25]=16;
    info[27]=6;
    info[31]=5;info[32]=11;
    info[33]=6;info[34]=5;
    info[35]=5;info[36]=0;
    assert(!describe(&m,0x114,info)); /* invalid pitch */
    putword(info+16,1600);
    assert(describe(&m,0x114,info));
    Byte src[800]={15,1,14,4,0,8,2,7},line[3200];
    assert(vbe_row(&m,src,line)==line);
    assert(line[0]==255 && line[1]==255 && line[2]==16 && line[3]==0);
    info[34]=2;
    assert(!describe(&m,0x114,info)); /* overlapping masks */
    assert(vbe_row(&a,src,line)==src);
    static Byte block[640*16];
    static Planes planes;
    for (unsigned x=0;x<sizeof block;++x) block[x]=(x*3+x/7)&15;
    vga_strip(block,planes);
    for (unsigned p=0;p<4;++p)
        for (unsigned x=0;x<sizeof block;++x)
            assert(((planes[p][x/8]>>(7-(x%8)))&1)==((block[x]>>p)&1));
}

#ifdef __DJGPP__
#include "video.c"

/* DOSBox VBE 103h and VGA 12h. Read the last pixel back from VRAM,
   including a nonzero window or all four VGA planes. */
static int inspect(void) {
    Byte value;
    __dpmi_regs r;
    if (screen.mode.code==0x12) {
        unsigned last=0;
        for (unsigned p=0;p<4;++p) {
            outportw(0x3ce,4u|(p<<8));
            dosmemget(0xa0000+80*480-1,1,&value);
            last|=(value&1)<<p;
        }
        outportw(0x3ce,4);
        return last==13;
    }
    if (screen.mode.code!=0x103) return 0;
    unsigned pos=screen.mode.pitch*599+799;
    if (!vbe(&r,5,0,0,pos/screen.mode.step,0)) return 0;
    dosmemget(screen.mode.base+(pos%screen.mode.step),1,&value);
    return value==13;
}

static int exercise(unsigned expected) {
    Byte before[4000],after[4000];
    dosmemget(0xb8000,sizeof before,before);
    int seg_selector,seg=__dpmi_allocate_dos_memory(1,&seg_selector);
    if (seg<0) return 0;
    text_font(0);
    Byte saved[16],sample[16]={0x3c,0x7e,0x42,0x3c};
    memcpy(saved,screen.font[0x80],16);
    screen.active_font=0;
    dosmemput(sample,16,seg*16u);
    __dpmi_regs f;
    bios(&f,0x1100,0x1000,1,0x80,seg);
    int opened=lmx_video_open(0,0);
    if (!opened) {
        dosmemput(saved,16,seg*16u);
        bios(&f,0x1100,0x1000,1,0x80,seg);
        __dpmi_free_dos_memory(seg_selector);
        return 0;
    }
    int font_ok=screen.active_font && !memcmp(screen.font[0x80],sample,16);
    unsigned mode=screen.mode.code, w=lmx_video_width(), h=lmx_video_height();
    lmx_video_clear(1);
    lmx_video_cell(0,0,'A',0x1f);
    int cached=lmx_video_present() && !screen.dirty[0];
    lmx_video_cell(0,0,'A',0x1f);
    cached=cached && !screen.dirty[0];
    lmx_video_cell(1,2,'B',0x1e);
    cached=cached && screen.dirty[2] && lmx_video_present() && !screen.dirty[2];
    Byte *pixels=lmx_video_pixels();
    unsigned fg=0;
    for (unsigned y=0;y<16;++y)
        for (unsigned x=0;x<8;++x) fg+=pixels[y*w+x]==15;
    lmx_video_cell(lmx_video_cols(),0,'X',0xf0);
    lmx_video_cell(0,lmx_video_rows(),'X',0xf0);
    pixels[w*h-1]=13;
    int ok=cached && !lmx_video_open(0,0) && fg && fg<128 && mode==expected &&
        w==(expected==0x12 ? 640u : 800u) && h==(expected==0x12 ? 480u : 600u) &&
        lmx_video_present() && inspect();
    lmx_video_close();
    lmx_video_close();
    dosmemget(0xb8000,sizeof after,after);
    __dpmi_regs r;
    text_font(0);
    dosmemput(saved,16,seg*16u);
    bios(&f,0x1100,0x1000,1,0x80,seg);
    __dpmi_free_dos_memory(seg_selector);
    screen.active_font=0;
    ok=ok && font_ok && !memcmp(screen.font[0x80],sample,16) &&
        !memcmp(before,after,sizeof before) && !lmx_video_pixels() && !lmx_video_present() && bios(&r,0x0f00,0,0,0,0) && r.h.al==3;
    printf("mode=%x %ux%u glyph=%u font=%d %s\n",mode,w,h,fg,font_ok,ok ? "PASS" : "FAIL");
    return ok;
}
int main(int argc, char **argv) {
    raster_test();
    unsigned mode=argc>1 && !strcmp(argv[1],"vga") ? 0x12 : 0x103;
    return !exercise(mode) || !exercise(mode);
}
#else
int main(void) {
    raster_test();
    puts("VBE mode filtering, pitch, banks, RGB and VGA planes PASS");
    return 0;
}
#endif
