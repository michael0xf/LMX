/* GDI uses the native, memory-only raster decoder. Never re-open a file
   by name. Commander has already pinned and checked the input descriptor. */
#include "nt_picture.h"
#include <image.h>
#include <io.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int active,actual,dx,dy,page,pages;
    int width,height,bytes;
    unsigned char *source;
    unsigned *pixels;
    RECT cells;
    char status[128];
} Picture;
static Picture pic;

int nc_picture_name(const char *name){
    static const char *const suffix[]={
        ".png",".jpg",".jpeg",".jpe",".bmp",".gif",".tif",".tiff",".ico",
        ".qoi",".tga",".psd",".hdr",".pbm",".pgm",".ppm",".pnm",".pam",NULL
    };
    const char *ext=name?strrchr(name,'.'):NULL;
    if(!nt_window() || !ext || ext==name) return 0;
    for(int i=0;suffix[i];i++) if(!_stricmp(ext,suffix[i])) return 1;
    return 0;
}
int nc_picture_active(void){return pic.active;}
int nc_picture_ready(void){return pic.pixels!=NULL;}
char *nc_picture_status(void){return pic.status;}
void nc_picture_rect(int x,int y,int w,int h){
    pic.cells=(RECT){x,y,x+w,y+h};
}
void nc_picture_close(void){
    if(pic.pixels) nc_image_free(pic.pixels);
    free(pic.source);
    memset(&pic,0,sizeof pic);
}
static void describe(void){
    snprintf(pic.status,sizeof pic.status,"%dx%d  %s",pic.width,pic.height,pic.actual?"1:1":"Fit");
    if(pic.pages>1){
        size_t n=strlen(pic.status);
        snprintf(pic.status+n,sizeof pic.status-n,"  %d/%d",pic.page+1,pic.pages);
    }
}
static void decode(int page){
    unsigned *pixels=NULL;
    int w,h,pages;
    if(nc_image_decode_page(pic.source,pic.bytes,page,&pages,&pixels,&w,&h)!=1){
        strcpy(pic.status,"Cannot decode image");
        return;
    }
    if(pic.pixels) nc_image_free(pic.pixels);
    pic.width=w; pic.height=h;
    pic.pixels=pixels;
    pic.page=page; pic.pages=pages;
    pic.dx=pic.dy=pic.actual=0;
    /* Straight ARGB to opaque BGRX for a 32-bit BI_RGB bitmap. */
    for(int i=0;i<w*h;i++){
        unsigned c=pixels[i],a=c>>24;
        if(a==255) continue;
        unsigned gray=(((i%w)/8+(i/w)/8)&1)?170:215;
        unsigned base=(255-a)*gray;
        unsigned r=(((c>>16)&255)*a+base+127)/255;
        unsigned g=(((c>>8)&255)*a+base+127)/255;
        unsigned b=((c&255)*a+base+127)/255;
        pixels[i]=(r<<16)|(g<<8)|b;
    }
    describe();
}
static int begin(long long size){
    nc_picture_close();
    pic.active=1;
    if(size<=0 || size>NC_IMAGE_BYTES){
        strcpy(pic.status,"Invalid image size");
        return 0;
    }
    pic.bytes=(int)size;
    pic.source=malloc(pic.bytes);
    if(!pic.source){strcpy(pic.status,"Not enough memory");return 0;}
    return 1;
}
void nc_picture_load(int fd,long long size){
    if(!begin(size)) return;
    long long old=_lseeki64(fd,0,SEEK_CUR);
    int used=0;
    if(old>=0 && _lseeki64(fd,0,SEEK_SET)==0){
        while(used<pic.bytes){
            int n=_read(fd,pic.source+used,min(pic.bytes-used,65536));
            if(n<=0) break;
            used+=n;
        }
        if(_lseeki64(fd,old,SEEK_SET)!=old) used=0;
    }
    if(used!=pic.bytes){strcpy(pic.status,"Cannot read image");return;}
    decode(0);
}
void nc_picture_memory(void *data,int size){
    if(!begin(data?size:0)) return;
    memcpy(pic.source,data,size);
    decode(0);
}
int nc_picture_page(int step){
    if(pic.pages<2) return 0;
    int page=pic.page+step;
    if(page>=0 && page<pic.pages) decode(page);
    return 1;
}
void nc_picture_move(int key){
    if(!pic.pixels) return;
    if(key==13){
        pic.actual=!pic.actual;
        pic.dx=pic.dy=0;
        describe();
    }
    if(!pic.actual) return;
    if(key==1101 || key==1203) pic.dy=max(0,pic.dy-24);
    if(key==1102 || key==1204) pic.dy=min(pic.height,pic.dy+24);
    if(key==1107) pic.dx=max(0,pic.dx-24);
    if(key==1108) pic.dx=min(pic.width,pic.dx+24);
}
#ifdef NT_GDI
void nt_picture_draw(HDC dc,int cw,int ch){
    if(!pic.pixels) return;
    RECT r=pic.cells;
    int w=(r.right-r.left)*cw,h=(r.bottom-r.top)*ch;
    if(w<1 || h<1) return;
    int sw=pic.width,sh=pic.height,dx=0,dy=0,dw=w,dh=h;
    if(pic.actual){
        dw=sw=min(w,pic.width);
        dh=sh=min(h,pic.height);
        dx=pic.dx=min(pic.dx,pic.width-sw);
        dy=pic.dy=min(pic.dy,pic.height-sh);
    }else if((long long)w*sh>(long long)h*sw){
        dw=max(1,(int)((long long)sw*h/sh));
    }else{
        dh=max(1,(int)((long long)sh*w/sw));
    }
    BITMAPINFO info={0};
    info.bmiHeader.biSize=sizeof(BITMAPINFOHEADER);
    info.bmiHeader.biWidth=pic.width;
    /* On NT 4 the vertical source origin flips for a nonzero crop
       offset, even for a top-down DIB. Pass a complete band of rows. */
    info.bmiHeader.biHeight=-sh;
    info.bmiHeader.biPlanes=1;
    info.bmiHeader.biBitCount=32;
    info.bmiHeader.biCompression=BI_RGB;
    int old=SetStretchBltMode(dc,COLORONCOLOR);
    StretchDIBits(dc,r.left*cw+(w-dw)/2,r.top*ch+(h-dh)/2,dw,dh,dx,0,sw,sh,
                  pic.pixels+(size_t)dy*pic.width,&info,DIB_RGB_COLORS,SRCCOPY);
    if(old) SetStretchBltMode(dc,old);
}
#endif
