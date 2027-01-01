#ifndef NC_ITEM_PREVIEWS_H
#define NC_ITEM_PREVIEWS_H

/* One decoder, one request. The current frame is the queue: after each
   completion pick another visible item. No borrowed LMX paths, SDL surfaces
   or cell pointers cross into the worker. */
static struct {
    SDL_Thread *thread;
    SDL_Semaphore *start;
    SDL_AtomicInt ready,stop;
    Uint32 wake;
    char *key;
    unsigned slot,revision;
    int kind,side;
    unsigned *pixels;
} nc_preview;

/* The bundled fallback strikes cover these UI symbols even on a host
   with no music notation or emoji fonts. */
static const char *nc_file_symbol(const char *path) {
    const char *base=strrchr(path,'/');
    const char *ext=strrchr(base?base+1:path,'.');
    if (!ext || !ext[1] || !SDL_strcasecmp(ext,".txt")) return "▤";
    if (!SDL_strcasecmp(ext,".var")) return "x";
    if (!SDL_strcasecmp(ext,".zip")) return "▦";
    static const char *const audio[]={".mp3",".ogg",".wav",".flac",".m4a",".aac",".amr",".opus",".wma",".mid",".midi"};
    for (size_t i=0;i<SDL_arraysize(audio);i++)
        if (!SDL_strcasecmp(ext,audio[i])) return "♫";
    return NULL;
}

#if defined(SDL_PLATFORM_ANDROID)
static unsigned *nc_platform_icon(void) {
    JNIEnv *env=(JNIEnv *)SDL_GetAndroidJNIEnv();
    if (!env) return NULL;
    jint *pixels=NULL;
    if ((*env)->PushLocalFrame(env,8)==0) {
        jobject activity=(jobject)SDL_GetAndroidActivity();
        jclass cls=activity?(*env)->GetObjectClass(env,activity):NULL;
        jmethodID load=cls?(*env)->GetMethodID(env,cls,"lmxItemIcon","([BII)[I"):NULL;
        int n=(int)strlen(nc_preview.key),count=nc_preview.side*nc_preview.side;
        jbyteArray key=load?(*env)->NewByteArray(env,n):NULL;
        if (key) {
            (*env)->SetByteArrayRegion(env,key,0,n,(const jbyte *)nc_preview.key);
            jintArray rgba=(*env)->ExceptionCheck(env)?NULL:(jintArray)(*env)->CallObjectMethod(
                env,activity,load,key,nc_preview.kind,nc_preview.side);
            if (!(*env)->ExceptionCheck(env) && rgba && (*env)->GetArrayLength(env,rgba)==count) {
                pixels=malloc((size_t)count*sizeof *pixels);
                if (pixels) (*env)->GetIntArrayRegion(env,rgba,0,count,pixels);
            }
        }
        (*env)->PopLocalFrame(env,NULL);
    }
    if ((*env)->ExceptionCheck(env)) {
        (*env)->ExceptionClear(env);
        free(pixels);
        return NULL;
    }
    return (unsigned *)pixels;
}
#endif

#include "../photo/port_photo.h"
#include <sys/stat.h>

/* Read a bounded regular file on the worker. Never follow a directory
   entry that changed to a device, pipe, or symlink after listing. */
static unsigned *nc_preview_image(const char *path,int side) {
    unsigned char *bytes=NULL;
    int count=0;
#ifdef _WIN32
    WCHAR wide[8192];
    if (path[0]=='/' && path[1] && path[2]==':') path++;
    if (!MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,path,-1,wide,8192)) return NULL;
    for (WCHAR *q=wide;*q;q++) if (*q=='/') *q='\\';
    HANDLE file=CreateFileW(wide,GENERIC_READ,FILE_SHARE_READ|FILE_SHARE_WRITE|FILE_SHARE_DELETE,
                            NULL,OPEN_EXISTING,FILE_FLAG_OPEN_REPARSE_POINT,NULL);
    if (file==INVALID_HANDLE_VALUE) return NULL;
    BY_HANDLE_FILE_INFORMATION info;
    if (GetFileType(file)==FILE_TYPE_DISK && GetFileInformationByHandle(file,&info) &&
        !(info.dwFileAttributes&(FILE_ATTRIBUTE_REPARSE_POINT|FILE_ATTRIBUTE_DIRECTORY)) &&
        !info.nFileSizeHigh && info.nFileSizeLow && info.nFileSizeLow<=NC_IMAGE_BYTES) {
        DWORD got=0;
        bytes=malloc(info.nFileSizeLow);
        if (bytes && ReadFile(file,bytes,info.nFileSizeLow,&got,NULL) && got==info.nFileSizeLow)
            count=(int)got;
    }
    CloseHandle(file);
#else
    if (!strncmp(path,"/dev/",5) || !strncmp(path,"/sys/",5) || !strncmp(path,"/proc/",6)) return NULL;
    int fd=open(path,O_RDONLY|O_NONBLOCK|O_NOFOLLOW|O_CLOEXEC);
    if (fd<0) return NULL;
    struct stat st;
    if (!fstat(fd,&st) && S_ISREG(st.st_mode) && st.st_size>0 && st.st_size<=NC_IMAGE_BYTES) {
        bytes=malloc((size_t)st.st_size);
        while (bytes && count<st.st_size) {
            ssize_t n=read(fd,bytes+count,(size_t)st.st_size-count);
            if (n<0 && errno==EINTR) continue;
            if (n<=0) { count=0; break; }
            count+=(int)n;
        }
    }
    close(fd);
#endif
    unsigned *square=count?nc_photo_thumbnail(bytes,count,side):NULL;
    free(bytes);
    return square;
}
static int nc_is_image(const char *path) {
    int type=nc_format(path);
    return type>=0 && strcmp(nc_formats[type],".pdf");
}
static unsigned *nc_preview_load(void) {
    if (nc_preview.kind==NC_FILE_ICON && nc_is_image(nc_preview.key)) {
        unsigned *square=nc_preview_image(nc_preview.key,nc_preview.side);
        if (square) return square;
    }
#if defined(SDL_PLATFORM_ANDROID)
    /* Package, MIME handler, video frame or a device-only image codec. */
    return nc_platform_icon();
#else
    return NULL;
#endif
}

static int SDLCALL nc_preview_worker(void *unused) {
    (void)unused;
    for (;;) {
        SDL_WaitSemaphore(nc_preview.start);
        if (SDL_GetAtomicInt(&nc_preview.stop)) return 0;
        nc_preview.pixels=nc_preview_load();
        SDL_SetAtomicInt(&nc_preview.ready,1);
        SDL_Event event={0};
        event.type=nc_preview.wake;
        SDL_PushEvent(&event);
    }
}

static void nc_preview_close(void) {
    if (nc_preview.thread) {
        SDL_SetAtomicInt(&nc_preview.stop,1);
        SDL_SignalSemaphore(nc_preview.start);
        SDL_WaitThread(nc_preview.thread,NULL);
    }
    if (nc_preview.start) SDL_DestroySemaphore(nc_preview.start);
    free(nc_preview.key);
    free(nc_preview.pixels);
    memset(&nc_preview,0,sizeof nc_preview);
}

static int nc_preview_side(void) {
    return SDL_min(512,2*ui.ch);
}

static void nc_preview_schedule(const NcFrame *f) {
    int side=nc_preview_side();
    if (nc_preview.key || !f || f->failed || side<=0 || photo.worker) return;
    for (size_t i=0;i<SDL_arraysize(nc_icons);i++) {
        NcCachedIcon *icon=nc_icons+i;
        if (icon->seen!=f->serial || !icon->key || icon->loaded==side ||
            (icon->kind!=NC_APP_ICON && icon->kind!=NC_FILE_ICON)) continue;
#if !defined(SDL_PLATFORM_ANDROID)
        if (icon->kind!=NC_FILE_ICON || !nc_is_image(icon->key)) continue;
#endif
        if (icon->kind==NC_FILE_ICON && nc_file_symbol(icon->key)) {
            icon->loaded=side;
            continue;
        }
        if (!nc_preview.thread) {
            nc_preview.wake=SDL_RegisterEvents(1);
            if (!nc_preview.wake) return;
            nc_preview.start=SDL_CreateSemaphore(0);
            if (!nc_preview.start) return;
            nc_preview.thread=SDL_CreateThread(nc_preview_worker,"item-icons",NULL);
            if (!nc_preview.thread) { nc_preview_close(); return; }
        }
        nc_preview.key=strdup(icon->key);
        if (!nc_preview.key) return;
        nc_preview.slot=(unsigned)i;
        nc_preview.revision=icon->revision;
        nc_preview.kind=icon->kind;
        nc_preview.side=side;
        SDL_SignalSemaphore(nc_preview.start);
        return;
    }
}

/* Only the display thread replaces surfaces. Match the identity again:
   a directory refresh or rapid scroll can reuse the slot during a decode. */
static unsigned nc_preview_collect(void) {
    if (!SDL_GetAtomicInt(&nc_preview.ready)) return 0;
    SDL_SetAtomicInt(&nc_preview.ready,0);
    NcCachedIcon *icon=nc_icons+nc_preview.slot;
    int side=nc_preview.side;
    unsigned changed=0;
    if (icon->key && icon->revision==nc_preview.revision && icon->kind==nc_preview.kind &&
        side==nc_preview_side() && !strcmp(icon->key,nc_preview.key)) {
        icon->loaded=side;
        if (nc_preview.pixels) {
            SDL_Surface *s=SDL_CreateSurface(side,side,SDL_PIXELFORMAT_ARGB8888);
            if (s) {
                for (int y=0;y<side;y++)
                    memcpy((char *)s->pixels+y*s->pitch,nc_preview.pixels+y*side,(size_t)side*sizeof(unsigned));
                if (icon->surface) SDL_DestroySurface(icon->surface);
                icon->surface=s;
                changed=nc_preview.slot+1;
            }
        }
    }
    free(nc_preview.key);
    free(nc_preview.pixels);
    nc_preview.key=NULL;
    nc_preview.pixels=NULL;
    return changed;
}
#endif
