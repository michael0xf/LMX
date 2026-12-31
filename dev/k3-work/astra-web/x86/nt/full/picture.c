/* Commander Full for NT 4. Keep straight alpha in the immutable source.
   The checkerboard is applied only when painting a GDI bitmap. */
#include "nt_picture.h"
#include "nt_paint_api.h"
#include <image.h>
#include <io.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* NT 4 has only the 32-bit millisecond timer. Extend it on the UI thread. */
static uint64_t nt_ticks(void){
    static DWORD last;
    static uint64_t elapsed;
    DWORD now=GetTickCount();
    elapsed+=(DWORD)(now-last);
    last=now;
    return elapsed;
}
#define NT_COUNT(a) (sizeof(a)/sizeof((a)[0]))
#include "nt_gif.h"
static int paint_start;
#include "nt_brush.h"

static struct {
    int active,actual,rendered,dx,dy,index,paused,remaining,finished;
    uint64_t deadline;
    RECT cells;
    char status[128];
} viewer;

int nt_gdi(void){
#ifdef NT_GDI
    return 1;
#else
    return 0;
#endif
}
int nc_picture_name(const char *name){return nt_gdi() && nc_format(name)>=0;}
int nc_picture_active(void){return viewer.active;}
int nc_picture_ready(void){return pic.pixels!=NULL;}
char *nc_picture_status(void){return viewer.status;}
void nc_picture_rect(int x,int y,int w,int h){
    viewer.cells=(RECT){x,y,x+w,y+h};
}
/* Document previews are malloc-owned. Codec rasters have a private header. */
static void drop_page(void){
    if(viewer.rendered) free(pic.pixels);
    else nc_image_free(pic.pixels);
    nc_image_release(pic.original.data);
    viewer.rendered=0;
    pic.original=(NcImageJpeg){0};
    pic.pixels=NULL;
    pic.w=pic.h=0;
}
void nc_picture_close(void){
    /* Untouched timeline frames can still reference the viewer. */
    if(nc_paint_active()) nc_paint_end();
    if(pic.count){
        for(int i=0;i<pic.count;i++) free(pic.frames[i]);
        free(pic.frames);
        free(pic.delays);
    }else drop_page();
    free(pic.memory);
    gif_repeats=paint_start=0;
    memset(&pic,0,sizeof pic);
    memset(&viewer,0,sizeof viewer);
}
static void describe(void){
    char *s=viewer.status;
    snprintf(s,sizeof viewer.status,"%dx%d  %s",pic.w,pic.h,viewer.actual?"1:1":"Fit");
    size_t n=strlen(s);
    if(pic.count>1)
        snprintf(s+n,sizeof viewer.status-n,"  GIF %d/%d %d ms%s",viewer.index+1,pic.count,
                 pic.delays[viewer.index]*10,viewer.finished?" done":viewer.paused?" paused":" Space");
    else if(pic.pages>1)
        snprintf(s+n,sizeof viewer.status-n,"  %d/%d",pic.page+1,pic.pages);
}
static void frame_at(int index,uint64_t now){
    viewer.index=paint_start=index;
    pic.pixels=pic.frames[index];
    viewer.deadline=now+10*max(1,pic.delays[index]);
    describe();
}
/* Called from nt_input. An animation can shorten the current wait, but
   must never put the next key or a resize behind a sleeping UI thread. */
int nt_picture_tick(int *wait){
    if(nc_paint_active()) return nc_paint_tick(wait);
    if(pic.count<2 || viewer.paused || IsRectEmpty(&viewer.cells)) return 0;
    uint64_t now=nt_ticks();
    if(now>=viewer.deadline){
        if(viewer.index+1==pic.count && gif_repeats){
            if(viewer.remaining<=0){
                viewer.finished=viewer.paused=1;
                describe();
                return 1;
            }
            viewer.remaining--;
        }
        frame_at((viewer.index+1)%pic.count,now);
        return 1;
    }
    int left=(int)(viewer.deadline-now);
    if(*wait<0 || *wait>left) *wait=left;
    return 0;
}
#ifdef NT_GDI
unsigned *nt_document(const unsigned char *,int,int,int,int *,int *);
#endif
static void decode(int page){
    if(pic.bytes>=6 && (!memcmp(pic.memory,"GIF87a",6) || !memcmp(pic.memory,"GIF89a",6))){
        pic.count=nc_gif_read(pic.memory,pic.bytes,&pic.w,&pic.h,&pic.frames,&pic.delays);
        if(pic.count>1)
            viewer.remaining=gif_repeats=nt_repeat_count(pic.memory,pic.bytes);
        if(pic.count) frame_at(0,nt_ticks());
        else strcpy(viewer.status,"Cannot decode GIF");
        return;
    }
    drop_page();
    pic.page=page;
    int pages;
    int status=nc_image_decode_source(pic.memory,pic.bytes,page,&pages,
                                      &pic.pixels,&pic.w,&pic.h,&pic.original);
    if(pages>0) pic.pages=pages;
    viewer.dx=viewer.dy=viewer.actual=0;
#ifdef NT_GDI
    if(status==-1 || status==-2){
        pic.pixels=nt_document(pic.memory,pic.bytes,status,page,&pic.w,&pic.h);
        viewer.rendered=pic.pixels!=NULL;
    }
#endif
    if(!pic.pixels){
        if(pic.pages>1)
            snprintf(viewer.status,sizeof viewer.status,
                     "Cannot render page %d/%d  PgUp/PgDn",page+1,pic.pages);
        else strcpy(viewer.status,status==-1?"Cannot render PDF page":
                    status==-2?"Cannot render SVG":"Cannot decode image");
        return;
    }
    describe();
}
static int begin(long long size){
    nc_picture_close();
    viewer.active=1;
    if(size<=0 || size>NC_IMAGE_BYTES){
        strcpy(viewer.status,"Invalid image size");
        return 0;
    }
    pic.bytes=(int)size;
    pic.memory=malloc(pic.bytes);
    if(!pic.memory){strcpy(viewer.status,"Not enough memory");return 0;}
    return 1;
}
static void loaded(int used){
    if(used!=pic.bytes) strcpy(viewer.status,"Cannot read image");
    else decode(0);
    if(pic.pages<=1){free(pic.memory);pic.memory=NULL;}
}
void nc_picture_load(int fd,long long size){
    if(!begin(size)) return;
    long long old=_lseeki64(fd,0,SEEK_CUR);
    int used=0;
    if(old>=0 && _lseeki64(fd,0,SEEK_SET)==0){
        while(used<pic.bytes){
            int n=_read(fd,pic.memory+used,min(pic.bytes-used,65536));
            if(n<=0) break;
            used+=n;
        }
        if(_lseeki64(fd,old,SEEK_SET)!=old) used=0;
    }
    loaded(used);
}
void nc_picture_memory(void *data,int size){
    if(!begin(data?size:0)) return;
    memcpy(pic.memory,data,size);
    loaded(size);
}
int nc_picture_page(int step){
    if(pic.pages<2) return 0;
    int page=pic.page+step;
    if(page>=0 && page<pic.pages) decode(page);
    return 1;
}
void nc_picture_move(int key){
    if(!pic.pixels) return;
    if(pic.count>1 && key==32){
        if(viewer.finished){
            viewer.remaining=gif_repeats;
            viewer.finished=viewer.index=0;
        }
        viewer.paused=!viewer.paused;
        frame_at(viewer.index,nt_ticks());
    }
    if(key==13){
        viewer.actual=!viewer.actual;
        viewer.dx=viewer.dy=0;
        describe();
    }
    if(!viewer.actual) return;
    if(key==1101 || key==1203) viewer.dy=max(0,viewer.dy-24);
    if(key==1102 || key==1204) viewer.dy=min(pic.h,viewer.dy+24);
    if(key==1107) viewer.dx=max(0,viewer.dx-24);
    if(key==1108) viewer.dx=min(pic.w,viewer.dx+24);
}
#ifdef NT_GDI
#include "paint_gdi.h"
#endif
