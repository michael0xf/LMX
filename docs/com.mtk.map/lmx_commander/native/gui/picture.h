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
#include "picture_core.h"
static struct {
    SDL_Thread *worker;
    NcRaster running,queued,shown;
    int active,waiting,obsolete,actual,dx,dy,pendingPages;
    char message[112];
} photo;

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
    photo.active=photo.waiting=photo.actual=photo.dx=photo.dy=photo.pendingPages=0;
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
        int step=photo.pendingPages;
        photo.pendingPages=0;
        if (step && photo.shown.pages>1) {
            int target=SDL_clamp(photo.shown.page+step,0,photo.shown.pages-1);
            if (target!=photo.shown.page) return nc_picture_page(step);
        }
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
    if (photo.worker || photo.waiting) {
        /* The decoder owns running. Queue input without reading its fields. */
        photo.pendingPages=SDL_clamp(photo.pendingPages+step,-65535,65535);
        return 1;
    }
    if (r->pages<=1 || !r->memory) return 0;
    int page=SDL_clamp(r->page+step,0,r->pages-1);
    if (page==r->page) return 1;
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
#define NC_CELL_WIDTH ui.cw
#define NC_CELL_HEIGHT ui.ch
#include "picture_controls.h"
#undef NC_CELL_WIDTH
#undef NC_CELL_HEIGHT

static NcSurface nc_sdl_pixels(void) {
    NcViewport clip={0,0,ui.px,ui.py};
    nc_clip_span(&clip.x,&clip.y,&clip.w,&clip.h);
    return (NcSurface){(unsigned *)ui.canvas->pixels,ui.canvas->pitch/4,clip,NULL};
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
    nc_draw_picture(nc_sdl_pixels(),(NcViewport){x,y,w,h},r,photo.actual,&photo.dx,&photo.dy);
}
#endif
