#ifndef NC_APP_ICONS_H
#define NC_APP_ICONS_H

/* The frame only keeps slot numbers. A repaint must not dereference a
   discarded directory entry or reopen its shortcut, even after a resize. */
enum { NC_APP_ICON, NC_FILE_ICON, NC_FOLDER_ICON };
typedef struct {
    char *key;
    int kind;
    unsigned long long seen;
    SDL_Surface *surface;
} NcCachedIcon;
static NcCachedIcon nc_icons[256], *nc_pending_icon;
static void nc_icon_clear(NcCachedIcon *icon) {
    free(icon->key);
    if (icon->surface) SDL_DestroySurface(icon->surface);
    *icon=(NcCachedIcon){0};
}
static void nc_icons_close(void) {
    for (size_t i=0;i<SDL_arraysize(nc_icons);i++) nc_icon_clear(nc_icons+i);
    nc_pending_icon=NULL;
}
static NcCachedIcon *nc_icon_slot(NcFrame *f,int y,int x,int width,int kind,const char *key) {
    if (f->failed || x<0 || y<0 || width!=2 || y>=f->rows || x>f->cols-2 || !key) return NULL;
    NcCachedIcon *slot=NULL;
    NcCell *row=f->cells+y*f->cols+x;
    for (size_t i=0;i<SDL_arraysize(nc_icons);i++) {
        NcCachedIcon *entry=nc_icons+i;
        if (entry->key && entry->kind==kind && !strcmp(entry->key,key)) {
            row[0].appIcon=row[1].appIcon=(unsigned short)(i+1);
            entry->seen=f->serial;
            return NULL;
        }
        if (entry->seen!=f->serial && (!slot || entry->seen<slot->seen)) slot=entry;
    }
    if (!slot) return NULL;
    nc_icon_clear(slot);
    slot->key=strdup(key);
    if (!slot->key) return NULL;
    slot->kind=kind;
    slot->seen=f->serial;
    row[0].appIcon=row[1].appIcon=(unsigned short)(slot-nc_icons+1);
    return slot;
}

#if defined(NC_MAC_APPS)
SDL_Surface *nc_mac_icon(const char *path);
#define nc_shell_icon(path,kind) nc_mac_icon(path)
#elif defined(_WIN32)
#include <shellapi.h>
/* Draw over black and white to recover both alpha and legacy AND masks.
   For ordinary files ask for the registered type, without opening the file. */
static SDL_Surface *nc_shell_icon(const char *path,int kind) {
    if (path[0]=='/' && path[1] && path[2]==':') ++path;
    WCHAR wide[4096];
    if (!MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,path,-1,wide,4096)) return NULL;
    for (WCHAR *p=wide;*p;p++) if (*p=='/') *p='\\';
    SHFILEINFOW info={0};
    UINT flags=SHGFI_ICON|SHGFI_LARGEICON;
    if (kind!=NC_APP_ICON) flags|=SHGFI_USEFILEATTRIBUTES;
    DWORD attr=kind==NC_FOLDER_ICON?FILE_ATTRIBUTE_DIRECTORY:FILE_ATTRIBUTE_NORMAL;
    if (!SHGetFileInfoW(wide,attr,&info,sizeof info,flags) || !info.hIcon) return NULL;
    SDL_Surface *out=NULL;
    HDC dc=CreateCompatibleDC(NULL);
    BITMAPINFO bitmap={0};
    bitmap.bmiHeader.biSize=sizeof(BITMAPINFOHEADER);
    bitmap.bmiHeader.biWidth=32;
    bitmap.bmiHeader.biHeight=-64;
    bitmap.bmiHeader.biPlanes=1;
    bitmap.bmiHeader.biBitCount=32;
    void *data=NULL;
    HBITMAP dib=dc?CreateDIBSection(dc,&bitmap,DIB_RGB_COLORS,&data,NULL,0):NULL;
    if (dib && data) {
        HGDIOBJ previous=SelectObject(dc,dib);
        unsigned *px=data;
        memset(px,0,4096);
        memset(px+1024,255,4096);
        if (DrawIconEx(dc,0,0,info.hIcon,32,32,0,NULL,DI_NORMAL) &&
            DrawIconEx(dc,0,32,info.hIcon,32,32,0,NULL,DI_NORMAL)) {
            GdiFlush();
            out=SDL_CreateSurface(32,32,SDL_PIXELFORMAT_ARGB8888);
            if (out) for (int i=0;i<1024;i++) {
                unsigned rgb=px[i],a=255-((px[i+1024]&255)-(rgb&255));
                if (a>255) a=255;
                unsigned color=a<<24;
                if (a) for (int shift=0;shift<=16;shift+=8) {
                    unsigned v=(((rgb>>shift)&255)*255+a/2)/a;
                    color|=(v>255?255:v)<<shift;
                }
                ((unsigned *)out->pixels)[i/32*(out->pitch/4)+i%32]=color;
            }
        }
        SelectObject(dc,previous);
    }
    if (dib) DeleteObject(dib);
    if (dc) DeleteDC(dc);
    DestroyIcon(info.hIcon);
    return out;
}
#else
/* Only small, ordinary PNGs from a known theme. Never decode file
   contents while the user moves through a directory. */
static SDL_Surface *nc_icon_png(const unsigned char *data,size_t size) {
    if (!data || size<33 || size>65536 || memcmp(data,"\x89PNG\r\n\x1a\n",8) ||
        memcmp(data+12,"IHDR",4)) return NULL;
    for (int offset=16;offset<=20;offset+=4)
        if (data[offset] || data[offset+1] || data[offset+2] ||
            !data[offset+3] || data[offset+3]>128) return NULL;
    unsigned *pixels=NULL;
    int w=0,h=0;
    if (nc_image_decode(data,(int)size,&pixels,&w,&h)!=1) return NULL;
    SDL_Surface *out=SDL_CreateSurface(w,h,SDL_PIXELFORMAT_ARGB8888);
    if (out) for (int i=0;i<h;i++)
        memcpy((unsigned char *)out->pixels+i*out->pitch,pixels+w*i,w*sizeof *pixels);
    nc_image_free(pixels);
    return out;
}
static const char *nc_file_type(const char *ext) {
    static const struct { const char *ext,*name; } types[]={
        {".png","image-x-generic"},{".jpg","image-x-generic"},{".jpeg","image-x-generic"},
        {".bmp","image-x-generic"},{".gif","image-x-generic"},{".svg","image-x-generic"},
        {".webp","image-x-generic"},{".mp3","audio-x-generic"},{".wav","audio-x-generic"},
        {".ogg","audio-x-generic"},{".mp4","video-x-generic"},{".mkv","video-x-generic"},
        {".pdf","application-pdf"},{".zip","package-x-generic"},{".gz","package-x-generic"},
        {".lm2","text-x-script"},{".lmx","text-x-script"},{".sh","text-x-script"},
        {".desktop","application-x-executable"},{".exe","application-x-executable"}
    };
    if (ext) for (size_t i=0;i<SDL_arraysize(types);i++)
        if (!SDL_strcasecmp(ext,types[i].ext)) return types[i].name;
    return "text-x-generic";
}
static SDL_Surface *nc_type_icon(const char *name,int folder) {
    static const char *const themes[]={"Adwaita","hicolor","gnome"};
    static const int sizes[]={32,48,24,16,64,96,128};
    const char *group=folder?"places":"mimetypes";
    for (size_t i=0;i<SDL_arraysize(themes);i++) for (size_t j=0;j<SDL_arraysize(sizes);j++) {
        char path[256];
        snprintf(path,sizeof path,"/usr/share/icons/%s/%dx%d/%s/%s.png",
                 themes[i],sizes[j],sizes[j],group,name);
        FILE *in=fopen(path,"rb");
        if (!in) continue;
        unsigned char data[65537];
        size_t n=fread(data,1,sizeof data,in);
        int ok=!ferror(in);
        fclose(in);
        SDL_Surface *out=ok?nc_icon_png(data,n):NULL;
        if (out) return out;
    }
    return NULL;
}
#endif

int nc_gui_app_icon(NcFrame *f,int y,int x,int width,const char *path,const char *name) {
#if defined(_WIN32) || defined(NC_MAC_APPS)
    (void)name;
    NcCachedIcon *slot=nc_icon_slot(f,y,x,width,NC_APP_ICON,path);
    if (slot) slot->surface=nc_shell_icon(path,NC_APP_ICON);
    return 1;
#else
    (void)path;
    if (photo.worker) return 1;
    nc_pending_icon=nc_icon_slot(f,y,x,width,NC_APP_ICON,name);
    return !nc_pending_icon;
#endif
}
void nc_app_png(const char *data,size_t size) {
#if defined(_WIN32) || defined(NC_MAC_APPS)
    (void)data; (void)size;
#else
    if (nc_pending_icon) nc_pending_icon->surface=nc_icon_png((const unsigned char *)data,size);
    nc_pending_icon=NULL;
#endif
}
void nc_gui_file_icon(NcFrame *f,int y,int x,int width,const char *path,int folder) {
    if (!path || !*path || photo.worker) return;
    const char *file=strrchr(path,'/');
    const char *ext=strrchr(file?file+1:path,'.');
    int kind=folder?NC_FOLDER_ICON:NC_FILE_ICON;
#if defined(_WIN32) || defined(NC_MAC_APPS)
    const char *key=folder?"folder":(ext?ext:"");
    NcCachedIcon *slot=nc_icon_slot(f,y,x,width,kind,key);
    if (slot) slot->surface=nc_shell_icon(path,kind);
#else
    const char *key=folder?"folder":nc_file_type(ext);
    NcCachedIcon *slot=nc_icon_slot(f,y,x,width,kind,key);
    if (slot) slot->surface=nc_type_icon(key,folder);
#endif
}
static void nc_draw_icon(unsigned slot,int x,int y,unsigned ink) {
    NcCachedIcon *icon=nc_icons+slot-1;
    int side=SDL_min(2*ui.cw,ui.ch);
    /* The left edge of a file column can be the panel's double frame.
       Leave its two strokes, the gap, and one pixel of breathing room. */
    int width=2*ui.cw;
    if (icon->kind!=NC_APP_ICON) {
        int margin=SDL_min(width/3,4*nc_gui_pixels(1));
        x+=margin;
        width-=margin;
        side=SDL_min(side,width);
    }
    if (icon->surface) {
        SDL_Surface *s=icon->surface;
        int size=SDL_max(1,SDL_min(side,ui.ch*9/10)),longer=SDL_max(s->w,s->h);
        int w=SDL_max(1,s->w*size/longer),h=SDL_max(1,s->h*size/longer);
        SDL_Rect dst={x+(width-w)/2,y+(ui.ch-h)/2,w,h};
        SDL_BlitSurfaceScaled(s,NULL,ui.canvas,&dst,SDL_SCALEMODE_NEAREST);
        return;
    }
    /* A local fallback for hosts with no installed icon theme. */
    int u=SDL_max(1,side/10);
    if (side<8) return;
    x+=width/2-4*u; y+=ui.ch/2-4*u;
    if (icon->kind==NC_FOLDER_ICON) {
        nc_fill(x,y+u,4*u,2*u,ink);
        nc_fill(x,y+2*u,8*u,5*u,ink);
    } else {
        int app=icon->kind==NC_APP_ICON;
        nc_fill(x+u,y,6*u,u,ink);
        nc_fill(x+u,y+7*u,6*u,u,ink);
        nc_fill(x+u,y,u,8*u,ink);
        nc_fill(x+6*u,y,u,8*u,ink);
        nc_fill(x+2*u,y+2*u,4*u,u,ink);
        nc_fill(x+3*u,y+4*u,2*u,app?2*u:u,ink);
    }
}
#endif
