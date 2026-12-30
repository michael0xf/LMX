/* FreeDOS x86, DJGPP. BIOS mode numbers and video windows are discovered at
   run time. All graphics writes use DPMI conventional memory transfers. */
#include "video.h"
#include "raster.h"
#include <dpmi.h>
#include <pc.h>
#include <stdlib.h>
#include <sys/movedata.h>

static struct {
    Mode mode;
    Byte *pixels, font[256][16];
    int changed, active_font, direct;
    /* One strip per text row. A retained pointer to the pixel array makes
       external writes invisible to this cache, so disable it in that case. */
    unsigned cell[37][100];
    Byte dirty[38];
    unsigned old_mode, old_vbe, page, cursor, shape, text_size, text_base;
    int state_selector;
    unsigned state_segment, state_kind;
    Byte *text;
} screen;

static int bios(__dpmi_regs *r, unsigned ax, unsigned bx, unsigned cx,
                unsigned dx, unsigned es) {
    memset(r,0,sizeof *r);
    r->x.ax=ax;
    r->x.bx=bx;
    r->x.cx=cx;
    r->x.dx=dx;
    r->x.es=es;
    return !__dpmi_int(0x10,r);
}

static int vbe(__dpmi_regs *r, unsigned fn, unsigned bx, unsigned cx,
               unsigned dx, unsigned es) {
    return bios(r,0x4f00+fn,bx,cx,dx,es) && r->x.ax==0x004f;
}

static void save_registers(void) {
    __dpmi_regs r;
    unsigned kind=0;
    if (vbe(&r,4,0,15,0,0)) kind=4;
    else if (bios(&r,0x1c00,0,7,0,0) && r.h.al==0x1c) kind=1;
    if (!kind || !r.x.bx || r.x.bx>1024) return;
    int seg=__dpmi_allocate_dos_memory(r.x.bx*4,&screen.state_selector);
    if (seg<0) return;
    if (kind==4 ? vbe(&r,4,0,15,1,seg) :
        (bios(&r,0x1c01,0,7,0,seg) && r.h.al==0x1c)) {
        screen.state_segment=seg;
        screen.state_kind=kind;
    } else __dpmi_free_dos_memory(screen.state_selector);
}

/* A FreeDOS code page may replace the ROM glyphs. In the standard VGA
   text layout the live map is in plane 2, with 32 bytes reserved per glyph.
   Keep the caller's sequencer and graphics controller programming intact. */
static Byte indexed(unsigned port, Byte index) {
    outportb(port,index);
    return inportb(port+1);
}

static void text_font(int restore) {
    Byte seq=inportb(0x3c4), gc=inportb(0x3ce);
    Byte mask=indexed(0x3c4,2), map=indexed(0x3c4,3), mem=indexed(0x3c4,4);
    Byte read=indexed(0x3ce,4), mode=indexed(0x3ce,5), misc=indexed(0x3ce,6);
    if (!(map&63)) {
        outportw(0x3c4,0x0402);
        outportw(0x3c4,0x0604);
        outportw(0x3ce,0x0204);
        outportw(0x3ce,0x0005);
        outportw(0x3ce,0x0406);
        for (unsigned i=0;i<256;++i) {
            unsigned pos=0xa0000+i*32;
            if (restore) dosmemput(screen.font[i],16,pos);
            else dosmemget(pos,16,screen.font[i]);
        }
        outportw(0x3ce,(misc<<8)|6);
        outportw(0x3ce,(mode<<8)|5);
        outportw(0x3ce,(read<<8)|4);
        outportw(0x3c4,(mem<<8)|4);
        outportw(0x3c4,(mask<<8)|2);
        screen.active_font=1;
    }
    outportb(0x3c4,seq);
    outportb(0x3ce,gc);
}

/* BIOS register save omits video memory. Keep the active DOS text page too. */
static int save_display(void) {
    __dpmi_regs r;
    if (!bios(&r,0x0f00,0,0,0,0)) return 0;
    screen.old_mode=r.h.al&127;
    screen.page=r.h.bh;
    if (vbe(&r,3,0,0,0,0) && (r.x.bx&0x3fff)>=0x100)
        screen.old_vbe=r.x.bx&0x7fff;
    if (!screen.old_vbe && (screen.old_mode<=3 || screen.old_mode==7)) {
        Byte bda[0x87];
        dosmemget(0x400,sizeof bda,bda);
        screen.text_size=2u*word(bda+0x4a)*(bda[0x84]+1);
        unsigned offset=word(bda+0x4e);
        if (!screen.text_size || offset+screen.text_size>32768) return 0;
        screen.text_base=(screen.old_mode==7 ? 0xb0000 : 0xb8000)+offset;
        if (!bios(&r,0x0300,screen.page<<8,0,0,0)) return 0;
        screen.shape=r.x.cx;
        screen.cursor=r.x.dx;
        screen.text=malloc(screen.text_size);
        if (!screen.text) return 0;
        dosmemget(screen.text_base,screen.text_size,screen.text);
        if (screen.old_mode==3 && word(bda+0x85)==16 &&
            bios(&r,0x1a00,0,0,0,0) && r.h.al==0x1a && r.h.bl==8)
            text_font(0);
    }
    save_registers();
    return 1;
}

void lmx_video_close(void) {
    if (!screen.changed) return;
    __dpmi_regs r;
    if (!screen.old_vbe || !vbe(&r,2,screen.old_vbe,0,0,0))
        bios(&r,screen.old_mode,0,0,0,0);
    if (screen.active_font) text_font(1);
    if (screen.state_kind) {
        if (screen.state_kind==4) vbe(&r,4,0,15,2,screen.state_segment);
        else bios(&r,0x1c02,0,7,0,screen.state_segment);
        __dpmi_free_dos_memory(screen.state_selector);
    }
    if (screen.text) {
        bios(&r,0x0500+screen.page,0,0,0,0);
        dosmemput(screen.text,screen.text_size,screen.text_base);
        bios(&r,0x0100,0,screen.shape,0,0);
        bios(&r,0x0200,screen.page<<8,0,screen.cursor,0);
    }
    free(screen.text);
    free(screen.pixels);
    memset(&screen,0,sizeof screen);
}

static int try_vbe(unsigned w, unsigned h, unsigned seg) {
    __dpmi_regs r;
    Byte info[256]={0};
    unsigned buffer=seg*16u;
    dosmemput(info,sizeof info,buffer);
    if (!vbe(&r,0,0,0,0,seg)) return 0;
    dosmemget(buffer,sizeof info,info);
    if (memcmp(info,"VESA",4) || word(info+4)<0x102) return 0;
    /* A BIOS may return its mode list in the same transfer buffer. */
    unsigned ptr=word(info+16)*16u+word(info+14);
    unsigned short list[512];
    unsigned n=0;
    for (;n<512 && ptr>=0x400 && ptr<=0xffffe;++n,ptr+=2) {
        dosmemget(ptr,2,list+n);
        if (list[n]==0xffff) break;
    }
    Mode choices[32]={0};
    for (unsigned i=0;i<n;++i) {
        Mode m;
        if (list[i]<0x100 || list[i]>0x1ff || !vbe(&r,1,0,list[i],0,seg)) continue;
        dosmemget(buffer,sizeof info,info);
        if (!describe(&m,list[i],info)) continue;
        unsigned rank=rank_mode(&m,w,h);
        if (!choices[rank].code) choices[rank]=m;
    }
    for (unsigned i=0;i<32;++i) {
        Mode m=choices[i];
        if (!m.code) continue;
        Byte *pixels=calloc(m.w,m.h);
        if (!pixels) continue;
        if (vbe(&r,2,m.code,0,0,0) && vbe(&r,5,m.window,0,0,0)) {
            if (m.bytes==1) {
                for (unsigned j=0;j<16;++j)
                    for (unsigned k=0;k<3;++k) info[j*3+k]=palette[j][k]>>2;
                dosmemput(info,48,buffer);
                bios(&r,0x1012,0,16,0,seg);
            }
            screen.pixels=pixels;
            screen.mode=m;
            return 1;
        }
        free(pixels);
    }
    return 0;
}

static int try_vga(void) {
    __dpmi_regs r;
    if (!bios(&r,0x12,0,0,0,0) || !bios(&r,0x0f00,0,0,0,0) ||
        (r.h.al&127)!=0x12) return 0;
    /* Standard mode 12h already maps the other fifteen EGA colours. */
    bios(&r,0x1010,1,0x0020,0,0);
    screen.mode=(Mode){.code=0x12,.w=640,.h=480,.pitch=80};
    screen.pixels=calloc(640,480);
    return screen.pixels!=NULL;
}

int lmx_video_open(unsigned w, unsigned h) {
    static int registered;
    if (screen.changed) return 0;
    if (!registered && atexit(lmx_video_close)) return 0;
    registered=1;
    __dpmi_regs r;
    if (!bios(&r,0x1130,0x0600,0,0,0)) return 0;
    unsigned font=r.x.es*16u+r.x.bp;
    if (font<0x400 || font>0x100000-sizeof screen.font) return 0;
    dosmemget(font,sizeof screen.font,screen.font);
    if (!save_display()) return 0;
    screen.changed=1;
    memset(screen.dirty,1,sizeof screen.dirty);
    int selector,seg=__dpmi_allocate_dos_memory(32,&selector);
    if (seg>=0) {
        int ok=try_vbe(w,h,seg);
        __dpmi_free_dos_memory(selector);
        if (ok) return 1;
    }
    if (try_vga()) return 1;
    lmx_video_close();
    return 0;
}

unsigned lmx_video_width(void) { return screen.mode.w; }
unsigned lmx_video_height(void) { return screen.mode.h; }
unsigned lmx_video_cols(void) { return screen.mode.w/8; }
unsigned lmx_video_rows(void) { return screen.mode.h/16; }
Byte *lmx_video_pixels(void) {
    if (screen.pixels) screen.direct=1;
    return screen.pixels;
}
void lmx_video_clear(Byte color) {
    if (!screen.pixels) return;
    memset(screen.pixels,color&15,screen.mode.w*screen.mode.h);
    memset(screen.cell,0,sizeof screen.cell);
    memset(screen.dirty,1,sizeof screen.dirty);
}

void lmx_video_cell(unsigned col, unsigned row, Byte cp, Byte attr) {
    if (col>=lmx_video_cols() || row>=lmx_video_rows()) return;
    unsigned tag=0x10000u+(attr<<8)+cp;
    if (!screen.direct && screen.cell[row][col]==tag) return;
    screen.cell[row][col]=tag;
    screen.dirty[row]=1;
    Byte *p=screen.pixels+row*16*screen.mode.w+col*8;
    for (unsigned y=0;y<16;++y) {
        unsigned glyph=screen.font[cp][y];
        for (unsigned x=0;x<8;++x) p[x]=(glyph&(128u>>x)) ? attr&15 : attr>>4;
        p+=screen.mode.w;
    }
}

int lmx_video_present(void) {
    Mode *m=&screen.mode;
    if (!screen.pixels) return 0;
    Byte line[800*4];
    if (m->code==0x12) {
        static Planes planes;
        for (unsigned y=0;y<m->h;y+=16) {
            if (!screen.direct && !screen.dirty[y/16]) continue;
            vga_strip(screen.pixels+y*m->w,planes);
            for (unsigned plane=0;plane<4;++plane) {
                outportw(0x3c4,2u|(0x100u<<plane));
                dosmemput(planes[plane],sizeof planes[plane],0xa0000+y*m->pitch);
            }
        }
        outportw(0x3c4,0x0f02);
        memset(screen.dirty,0,sizeof screen.dirty);
        return 1;
    }
    Bank bank={0,0};
    unsigned rows;
    for (unsigned y=0;y<m->h;y+=rows) {
        rows=1;
        if (!screen.direct && !screen.dirty[y/16]) continue;
        if (m->bytes==1 && m->pitch==m->w)
            while (y+rows<m->h && (screen.direct || screen.dirty[(y+rows)/16])) ++rows;
        const Byte *src=vbe_row(m,screen.pixels+y*m->w,line);
        unsigned pos=y*m->pitch, left=m->w*m->bytes*rows;
        while (left) {
            unsigned previous=bank.end;
            unsigned n=part(m,&bank,pos,left);
            __dpmi_regs r;
            if (previous!=bank.end && !vbe(&r,5,m->window,0,bank.start/m->step,0))
                return 0;
            dosmemput(src,n,m->base+(pos-bank.start));
            pos+=n;
            src+=n;
            left-=n;
        }
    }
    memset(screen.dirty,0,sizeof screen.dirty);
    return 1;
}
