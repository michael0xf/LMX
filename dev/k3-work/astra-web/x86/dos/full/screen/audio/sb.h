#ifndef LMX_DOS_SOUND_BLASTER_H
#define LMX_DOS_SOUND_BLASTER_H
/* Sound Blaster PCM output for the editor and player. This is included
   in screen.c, outside the LMX scheduling instrumentation. A single IRQ
   consumes complete blocks. No DOS services or heap access in the IRQ. */
#include "api.h"
#include <audio_edit/port_audio_edit_api.h>
#include <go32.h>
#include <pc.h>
#include <dpmi.h>
#include <sys/movedata.h>
#include <time.h>
#include <ctype.h>
#include <math.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <fcntl.h>
#include <unistd.h>
#include <io.h>

enum { SB_BYTES=16384, SB_BLOCK=4096 };
typedef struct { int base,irq,dma; } SbConfig;
typedef struct {
    SbConfig config;
    int rate,channels,hz,started,held;
    unsigned phase,last;
    double total;
    uclock_t stamp;
} SbStream;

static int sb_config(SbConfig *c) {
    const char *s=getenv("BLASTER");
    *c=(SbConfig){0,0,-1};
    if (!s) return 0;
    while (*s) {
        int tag=toupper((unsigned char)*s++);
        if (isspace(tag)) continue;
        char *next=NULL;
        long value=strtol(s,&next,tag=='A'?16:10);
        if (next==s) return 0;
        if (tag=='A') c->base=value;
        if (tag=='I') c->irq=value;
        if (tag=='D') c->dma=value;
        s=next;
    }
    /* Only touch configured, standard SB ports and 8-bit audio channels. */
    return c->base>=0x210 && c->base<=0x280 && !(c->base&15) &&
        (c->irq==5 || c->irq==7 || c->irq==10) &&
        (c->dma==0 || c->dma==1 || c->dma==3);
}
int nc_sb_configured(void) {
    SbConfig config;
    return sb_config(&config);
}
static volatile struct {
    unsigned sent,queued,flight;
    unsigned short dsp;
    int second_pic,failed;
} sb_irq;
static struct {
    SbStream *owner;
    _go32_dpmi_seginfo old,wrapper;
    int vector,selector,masked;
    unsigned long buffer;
} sb;

#define SB_INLINE static __inline__ __attribute__((always_inline))
SB_INLINE int sb_cmd(unsigned char b) {
    unsigned short port=sb_irq.dsp;
    for (int i=0;i<8192;i++) {
        unsigned char status;
        __asm__ volatile ("inb %w1,%0":"=a"(status):"d"(port));
        if (!(status&128)) {
            __asm__ volatile ("outb %0,%w1"::"a"(b),"d"(port));
            return 1;
        }
    }
    return 0;
}
SB_INLINE void sb_next(void) {
    unsigned n=sb_irq.queued-sb_irq.sent;
    if (n && !sb_irq.failed && !sb_irq.flight) {
        if (n>SB_BLOCK) n=SB_BLOCK;
        sb_irq.flight=n;
        /* DSP single-cycle transfer. The DMA controller automatically
           wraps at the ring boundary, so the producer can follow it. */
        if (!sb_cmd(0x14) || !sb_cmd(n-1) || !sb_cmd((n-1)>>8)) sb_irq.failed=1;
    }
}
static void __attribute__((noinline,noclone)) sb_interrupt(void) {
    unsigned char ack;
    __asm__ volatile ("inb %w1,%0":"=a"(ack):"d"(sb_irq.dsp+2));
    sb_irq.sent+=sb_irq.flight;
    sb_irq.flight=0;
    sb_next();
    if (sb_irq.second_pic) __asm__ volatile ("outb %0,$0xa0"::"a"((unsigned char)32));
    __asm__ volatile ("outb %0,$0x20"::"a"((unsigned char)32));
}
#undef SB_INLINE

static int sb_reset(int base) {
    outportb(base+6,1);
    uclock_t start=uclock();
    while (uclock()-start<UCLOCKS_PER_SEC/200000+1) {}
    outportb(base+6,0);
    for (int n=0;n<8192;n++)
        if ((inportb(base+14)&128) && inportb(base+10)==0xaa) return 1;
    return 0;
}
static int sb_read(void) {
    for (int i=0;i<8192;i++)
        if (inportb(sb_irq.dsp+2)&128) return inportb(sb_irq.dsp-2);
    return -1;
}
static int sb_mask(int irq,int mask) {
    int port=irq<8?0x21:0xa1,bit=1<<(irq&7),before=inportb(port);
    outportb(port,mask?before|bit:before&~bit);
    return before&bit;
}
static void sb_shutdown(void) {
    if (!sb.owner) return;
    SbConfig c=sb.owner->config;
    sb_mask(c.irq,1);
    sb_cmd(0xd0);
    outportb(10,4+c.dma);
    sb_cmd(0xd3);
    sb_reset(c.base);
    _go32_dpmi_set_protected_mode_interrupt_vector(sb.vector,&sb.old);
    _go32_dpmi_free_iret_wrapper(&sb.wrapper);
    __dpmi_free_dos_memory(sb.selector);
    sb.owner->started=0;
    sb.owner=NULL;
    sb_mask(c.irq,sb.masked);
}
static int sb_install(SbStream *s) {
    static int locked;
    static const unsigned char pages[]={0x87,0x83,0x81,0x82};
    if (sb.owner) return 0;
    if (!locked) {
        if (_go32_dpmi_lock_code(sb_interrupt,2048) ||
            _go32_dpmi_lock_data((void *)&sb_irq,sizeof sb_irq) ||
            atexit(sb_shutdown)) return 0;
        locked=1;
    }
    SbConfig c=s->config;
    memset((void *)&sb_irq,0,sizeof sb_irq);
    sb_irq.dsp=c.base+12;
    sb_irq.second_pic=c.irq>=8;
    if (!sb_reset(c.base) || !sb_cmd(0xe1)) return 0;
    int major=sb_read();
    if (major<2 || sb_read()<0) return 0;
    if (major>=4) {
        s->hz=22050;
        if (!sb_cmd(0x41) || !sb_cmd(s->hz>>8) || !sb_cmd(s->hz&255)) return 0;
    } else {
        s->hz=20000;
        if (!sb_cmd(0x40) || !sb_cmd(206)) return 0;
    }
    int seg=__dpmi_allocate_dos_memory(2*SB_BYTES/16,&sb.selector);
    if (seg<0) return 0;
    /* Keep even the exclusive end below the 8237 page boundary. Some
       DOSBox versions reject a transfer ending exactly at 65536. */
    sb.buffer=(unsigned long)seg*16;
    if ((sb.buffer&65535)+SB_BYTES>=65536) sb.buffer=(sb.buffer+65535)&~65535UL;
    sb.vector=(c.irq<8?_go32_info_block.master_interrupt_controller_base:
               _go32_info_block.slave_interrupt_controller_base)+(c.irq&7);
    sb.wrapper=(_go32_dpmi_seginfo){0};
    sb.wrapper.pm_selector=_go32_my_cs();
    sb.wrapper.pm_offset=(unsigned long)sb_interrupt;
    if (_go32_dpmi_get_protected_mode_interrupt_vector(sb.vector,&sb.old) ||
        _go32_dpmi_allocate_iret_wrapper(&sb.wrapper)) {
        __dpmi_free_dos_memory(sb.selector);
        return 0;
    }
    sb.masked=sb_mask(c.irq,1);
    if (_go32_dpmi_set_protected_mode_interrupt_vector(sb.vector,&sb.wrapper)) {
        _go32_dpmi_free_iret_wrapper(&sb.wrapper);
        __dpmi_free_dos_memory(sb.selector);
        sb_mask(c.irq,sb.masked);
        return 0;
    }
    sb.owner=s;
    int state=__dpmi_get_and_disable_virtual_interrupt_state();
    int port=c.dma*2;
    outportb(10,4+c.dma);
    outportb(12,0);
    outportb(11,0x58+c.dma);
    outportb(port,sb.buffer);
    outportb(port,sb.buffer>>8);
    outportb(pages[c.dma],sb.buffer>>16);
    outportb(port+1,(SB_BYTES-1)&255);
    outportb(port+1,(SB_BYTES-1)>>8);
    outportb(10,c.dma);
    __dpmi_get_and_set_virtual_interrupt_state(state);
    if (!sb_cmd(0xd1)) { sb_shutdown(); return 0; }
    sb_mask(c.irq,0);
    s->started=1;
    s->stamp=uclock();
    return 1;
}
void *nc_sb_device(int rate,int channels) {
    SbConfig cfg;
    if (rate<1 || rate>768000 || channels<1 || channels>2 || !sb_config(&cfg))
        return NULL;
    SbStream *s=calloc(1,sizeof *s);
    if (!s) return NULL;
    s->rate=rate;
    s->channels=channels;
    s->config=cfg;
    /* The editor creates its stream before pausing a running playlist.
       Reserve the device only when this stream first has samples. */
    s->hz=22050;
    return s;
}
int nc_sb_alive(void *stream) {
    SbStream *s=stream;
    if (!s) return 0;
    if (!s->started) return 1;
    if (sb.owner!=s || sb_irq.failed) return 0;
    uclock_t now=uclock();
    unsigned n=sb_irq.sent;
    if (s->last!=n || !sb_irq.flight || now<s->stamp) {
        s->last=n; s->stamp=now;
    }
    return now-s->stamp<2*UCLOCKS_PER_SEC;
}
int nc_sb_room(void *stream) {
    SbStream *s=stream;
    if (!nc_sb_alive(stream)) return 0;
    unsigned bytes=SB_BYTES-(s->started?sb_irq.queued-sb_irq.sent:0);
    uint64_t room=(uint64_t)bytes*s->rate/s->hz;
    return room>4096?4096:(int)room;
}
int nc_sb_pending(void *stream) {
    SbStream *s=stream;
    if (!s || !s->started || s!=sb.owner) return 0;
    unsigned bytes=sb_irq.queued-sb_irq.sent;
    return (int)(((uint64_t)bytes*s->rate+s->hz-1)/s->hz);
}
static void sb_publish(unsigned char *data,unsigned count) {
    unsigned pos=sb_irq.queued&(SB_BYTES-1);
    unsigned first=SB_BYTES-pos;
    if (first>count) first=count;
    dosmemput(data,first,sb.buffer+pos);
    if (first<count) dosmemput(data+first,count-first,sb.buffer);
    int state=__dpmi_get_and_disable_virtual_interrupt_state();
    sb_irq.queued+=count;
    sb_next();
    __dpmi_get_and_set_virtual_interrupt_state(state);
}
int nc_sb_push(void *stream,const float *data,int frames,double gain) {
    SbStream *s=stream;
    if (!s || !data || frames<1 || frames>nc_sb_room(s) || !isfinite(gain) || gain<0)
        return 0;
    if (!s->started && !sb_install(s)) return 0;
    unsigned char buffer[1024];
    unsigned used=0;
    for (int i=0;i<frames;i++) {
        double value=*data++;
        if (s->channels==2) value=(value+*data++)*0.5;
        if (!isfinite(value)) return 0;
        s->total+=value;
        s->held++;
        s->phase+=s->hz;
        if (s->phase>=(unsigned)s->rate) {
            double sample=(s->total/s->held)*gain;
            unsigned char b=sample<=-1?0:sample>=1?255:(unsigned char)(128.0+sample*127.0);
            s->total=0;
            s->held=0;
            do {
                s->phase-=s->rate;
                buffer[used++]=b;
                if (used==sizeof buffer) { sb_publish(buffer,used); used=0; }
            } while (s->phase>=(unsigned)s->rate);
        }
    }
    if (used) sb_publish(buffer,used);
    return !sb_irq.failed;
}
void nc_sb_stop(void *stream) {
    if (sb.owner==stream) sb_shutdown();
    free(stream);
}
#endif
