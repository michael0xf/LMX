#ifndef NC_GUI_PICTURE_H
#define NC_GUI_PICTURE_H
#include "image.h"
#include <errno.h>
#ifdef _WIN32
#include <io.h>
#define nc_drop_fd _close
#else
#include <fcntl.h>
#include <unistd.h>
#define nc_drop_fd close
#endif

/* The UI owns the displayed raster and one pending request. Only the
   worker touches its own duplicate of the open input and the new pixels.
   It cannot address the LMX graph. Reap before accepting any result. */
typedef struct {
    int fd,bytes,w,h,page,pages;
    unsigned *pixels;
    unsigned char *memory;
    NcImageJpeg original;
    int count, *delays;
    unsigned **frames;
} NcRaster;
static void nc_drop_gif(NcRaster *r) {
    for(int i=0;i<r->count;i++) free(r->frames[i]);
    free(r->frames);
    free(r->delays);
    r->frames=NULL;
    r->delays=NULL;
    r->count=0;
}
static struct {
    SDL_Thread *worker;
    NcRaster running,queued,shown;
    int active,waiting,obsolete,actual,dx,dy;
    char message[112];
} photo;

/* Canonical extensions first. Aliases open and save with the same codec
   without duplicating steps in the format selector. */
static const char *const nc_formats[]={
    ".png",".jpg",".webp",".gif",".bmp",".tiff",".pdf",".svg",".ico",
    ".qoi",".tga",".psd",".hdr",".pbm",".pgm",".ppm",".pnm",".pam"
};
static int nc_format(const char *path) {
    const char *s=path?strrchr(path,'.'):NULL;
    if (!s || s==path) return -1;
    if (!SDL_strcasecmp(s,".jpeg") || !SDL_strcasecmp(s,".jpe")) s=".jpg";
    if (!SDL_strcasecmp(s,".tif")) s=".tiff";
    for (int i=0;i<(int)SDL_arraysize(nc_formats);++i)
        if (!SDL_strcasecmp(s,nc_formats[i])) return i;
    return -1;
}
int nc_picture_name(const char *path) { return nc_format(path)>=0; }
int nc_picture_ready(void) { return photo.shown.pixels!=NULL; }
int nc_picture_active(void) { return photo.active; }
void nc_picture_close(void) {
    if (photo.shown.pixels) nc_image_free(photo.shown.pixels);
    nc_image_release(photo.shown.original.data);
    nc_drop_gif(&photo.shown);
    free(photo.shown.memory);
    photo.shown=(NcRaster){0};
    if (photo.waiting) {
        if (photo.queued.fd>=0) nc_drop_fd(photo.queued.fd);
        free(photo.queued.memory);
    }
    photo.obsolete=1;
    photo.active=photo.waiting=photo.actual=photo.dx=photo.dy=0;
}
static int SDLCALL nc_decode_task(void *ptr) {
    NcRaster *r=ptr;
    int done=r->memory?r->bytes:0;
    unsigned char *input=r->memory?r->memory:malloc((size_t)r->bytes);
    r->memory=NULL;
    while (input && done<r->bytes) {
#ifdef _WIN32
        int n=_read(r->fd,input+done,r->bytes-done);
#else
        int n=(int)pread(r->fd,input+done,r->bytes-done,done);
#endif
        if (n<0 && errno==EINTR) continue;
        if (n<=0) break;
        done+=n;
    }
    if (r->fd>=0) nc_drop_fd(r->fd);
    int pages=0;
    int ok=done==r->bytes ? nc_image_decode_source(input,done,r->page,&pages,
                                                 &r->pixels,&r->w,&r->h,&r->original) : 0;
    if (ok==1 || pages>1) r->pages=pages;
    if (ok==1 && done>=6 && (!memcmp(input,"GIF87a",6) || !memcmp(input,"GIF89a",6))) {
        int w=0,h=0;
        r->count=nc_gif_read(input,done,&w,&h,&r->frames,&r->delays);
        if(!r->count || w!=r->w || h!=r->h) {
            nc_drop_gif(r);
            nc_image_free(r->pixels);
            r->pixels=NULL;
            ok=0;
        }
    }
    /* Retain only a paged document. A bad page must not prevent going back. */
    if (r->pages>1) r->memory=input;
    else free(input);
    return ok;
}
static void nc_begin_task(void) {
    if (photo.worker || !photo.waiting) return;
    photo.running=photo.queued;
    photo.waiting=photo.obsolete=0;
    photo.worker=SDL_CreateThread(nc_decode_task,"Commander image",&photo.running);
    if (!photo.worker) {
        if (photo.running.fd>=0) nc_drop_fd(photo.running.fd);
        nc_drop_gif(&photo.running);
        free(photo.running.memory);
        strcpy(photo.message,"Cannot start decoder");
    }
}
static int nc_collect_picture(void) {
    if (!photo.worker || SDL_GetThreadState(photo.worker)!=SDL_THREAD_COMPLETE) return 0;
    int ok=0;
    SDL_WaitThread(photo.worker,&ok);
    photo.worker=NULL;
    if (photo.obsolete) {
        nc_image_free(photo.running.pixels);
        nc_image_release(photo.running.original.data);
        nc_drop_gif(&photo.running);
        free(photo.running.memory);
    } else {
        photo.shown=photo.running;
        if (ok==1) photo.message[0]=0;
        else if (ok==-1 && photo.shown.pages>1)
            snprintf(photo.message,sizeof photo.message,"Page %d/%d   No single supported raster   PgUp/PgDn",
                     photo.shown.page+1,photo.shown.pages);
        else if (ok==-1) strcpy(photo.message,"PDF: no single supported raster on this page");
        else if (ok==-2) strcpy(photo.message,"SVG: no single supported embedded raster");
        else strcpy(photo.message,"Invalid or unsupported image or page");
    }
    nc_begin_task();
    return photo.active;
}
/* Shutdown drops the queued request first. Poll the same completion path
   as the event loop without dispatching any more user input. */
int nc_picture_draining(void) {
    nc_collect_picture();
    return nc_gui_loading();
}
/* Take ownership of a complete, bounded Mix attachment. No filename is
   opened here. The same worker and decoder handle F3 for both sources. */
void nc_picture_memory(void *data,int bytes) {
    nc_picture_close();
    photo.active=1;
    photo.queued=(NcRaster){.fd=-1,.bytes=bytes,.memory=data};
    photo.waiting=1;
    strcpy(photo.message,"Reading image...");
    nc_begin_task();
}
void nc_picture_load(int fd,long long size) {
    nc_picture_close();
    photo.active=1;
    if (size>NC_IMAGE_BYTES) { strcpy(photo.message,"Image exceeds 64 MiB"); return; }
    if (fd<0 || size<=0) { strcpy(photo.message,"Cannot read image"); return; }
#ifdef _WIN32
    /* CmdText has a regular, binary input. No text reads run while F3 is
       showing an image. Seek before handing the duplicate to the worker. */
    int copy=_dup(fd);
    if (copy>=0 && _lseeki64(copy,0,SEEK_SET)<0) { _close(copy); copy=-1; }
#else
    int copy=fcntl(fd,F_DUPFD_CLOEXEC,0);
#endif
    if (copy<0) { strcpy(photo.message,"Cannot retain image input"); return; }
    photo.queued=(NcRaster){.fd=copy,.bytes=(int)size};
    photo.waiting=1;
    strcpy(photo.message,"Reading image...");
    nc_begin_task();
}
int nc_picture_page(int step) {
    const NcRaster *r=&photo.shown;
    if (photo.worker || photo.waiting) return 1;
    if (r->pages<=1 || !r->memory) return 0;
    int page=r->page+step;
    if (page<0 || page>=r->pages) return 1;
    photo.queued=(NcRaster){.fd=-1,.bytes=r->bytes,.page=page,.pages=r->pages,.memory=r->memory};
    nc_image_free(r->pixels);
    nc_image_release(r->original.data);
    photo.shown=(NcRaster){0};
    photo.dx=photo.dy=0;
    photo.waiting=1;
    snprintf(photo.message,sizeof photo.message,"Page %d/%d ...",page+1,photo.queued.pages);
    nc_begin_task();
    return 1;
}
char *nc_picture_status(void) {
    if (!photo.shown.pixels) return photo.message;
    int n=0;
    if (photo.shown.pages>1)
        n=snprintf(photo.message,sizeof photo.message,"Page %d/%d   ",photo.shown.page+1,photo.shown.pages);
    snprintf(photo.message+n,sizeof photo.message-n,"%d x %d   %s",photo.shown.w,photo.shown.h,
             photo.actual?"1:1":"Fit");
    return photo.message;
}
void nc_picture_move(int key) {
    if (key==13) { photo.actual=!photo.actual; photo.dx=photo.dy=0; }
    if (!photo.actual || !photo.shown.pixels) return;
    if (key==1107) photo.dx-=ui.cw*2;
    if (key==1108) photo.dx+=ui.cw*2;
    if (key==1101 || key==1203) photo.dy-=ui.ch;
    if (key==1102 || key==1204) photo.dy+=ui.ch;
}
static int nc_pan(int pos,int dim,int room) {
    return dim<=room || pos<0?0:pos>dim-room?dim-room:pos;
}
static unsigned nc_picture_colour(unsigned c,int x,int y) {
    unsigned a=c>>24;
    if (a==255) return c;
    unsigned gray=((x/8+y/8)&1)?170:215;
    unsigned back=gray*(255-a)+127;
    unsigned red=(((c>>16)&255)*a+back)/255;
    unsigned green=(((c>>8)&255)*a+back)/255;
    unsigned blue=((c&255)*a+back)/255;
    return 0xff000000|(red<<16)|(green<<8)|blue;
}
static void nc_blit_picture(const NcFrame *f) {
    const NcRaster *r=&photo.shown;
    if (!r->pixels || !f->imageWidth || !f->imageHeight) return;
    int x=f->imageX*ui.cw,y=f->imageY*ui.ch;
    if (x<0 || y<0 || x>=ui.px || y>=ui.py) return;
    int w=f->imageWidth*ui.cw,h=f->imageHeight*ui.ch;
    if (w>ui.px-x) w=ui.px-x;
    if (h>ui.py-y) h=ui.py-y;
    if (w<=0 || h<=0) return;
    int dw=w,dh=h;
    if (photo.actual) {
        if (dw>r->w) dw=r->w;
        if (dh>r->h) dh=r->h;
    } else if ((int64_t)w*r->h>(int64_t)h*r->w)
        dw=(int)((int64_t)h*r->w/r->h);
    else dh=(int)((int64_t)w*r->h/r->w);
    if (dw<1) dw=1;
    if (dh<1) dh=1;
    photo.dx=nc_pan(photo.dx,r->w,dw);
    photo.dy=nc_pan(photo.dy,r->h,dh);
    x+=(w-dw)/2; y+=(h-dh)/2;
    int x0=x,y0=y,cw=dw,ch=dh;
    nc_clip_span(&x0,&y0,&cw,&ch);
    if (cw<=0 || ch<=0) return;
    for (int j=0;j<ch;++j) {
        int py=y0+j, local=py-y;
        int sy=photo.actual?photo.dy+local:(int)((int64_t)local*r->h/dh);
        const unsigned *src=r->pixels+sy*r->w;
        unsigned *dst=(unsigned *)ui.canvas->pixels+py*(ui.canvas->pitch/4);
        for (int i=0;i<cw;++i) {
            int px=x0+i, localx=px-x;
            int sx=photo.actual?photo.dx+localx:(int)((int64_t)localx*r->w/dw);
            dst[px]=nc_picture_colour(src[sx],localx,local);
        }
    }
}
#endif
