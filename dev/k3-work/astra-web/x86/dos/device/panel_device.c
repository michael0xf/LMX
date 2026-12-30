/* DJGPP I/O for Panels. The LMX code owns both cursors and the active side. */
#include "panel_device.h"
#include "../threads/sched.h"
#ifdef LMX_DOS_VIDEO
#include "../video/video.h"
#endif
#include <dir.h>
#include <dirent.h>
#include <dpmi.h>
#include <errno.h>
#include <fcntl.h>
#include <keys.h>
#include <limits.h>
#include <pc.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>
#include <sys/stat.h>
#include <unistd.h>

typedef struct { char *name; int folder; } Item;
typedef struct {
    char path[PATH_MAX]; /* empty in the drives list */
    Item *items;
    int n,cap,top;
} Folder;
typedef struct { unsigned char cp,ink; } Cell;
static struct {
    Folder folder[2];
    Cell *cells;
    int cols,rows,active,opened,failed;
    char note[128];
#ifndef LMX_DOS_VIDEO
    Cell *saved;
    unsigned shape;
#endif
#ifdef LMX_DOS_SMOKE
    unsigned step,frames,drawn,visited;
#endif
} ui;

#include "mouse.h"

static void drop(Folder *p) {
    for (int i=0;i<p->n;++i) free(p->items[i].name);
    free(p->items);
    memset(p,0,sizeof *p);
}

static int append(Folder *p,const char *name,int folder) {
    if (p->n==p->cap) {
        if (p->cap>=INT_MAX/(int)sizeof(Item)/2) return 0;
        int cap=p->cap ? p->cap*2 : 32;
        Item *items=realloc(p->items,cap*sizeof *items);
        if (!items) return 0;
        p->items=items;
        p->cap=cap;
    }
    char *copy=strdup(name);
    if (!copy) return 0;
    p->items[p->n++]=(Item){copy,folder};
    return 1;
}

static int compare(const void *a,const void *b) {
    const Item *x=a,*y=b;
    if (x->folder!=y->folder) return y->folder-x->folder;
    return strcasecmp(x->name,y->name);
}

static int drives(Folder *p) {
    /* DOS IOCTL 4409 queries whether a logical drive is local or remote
       without changing the active drive or reading removable media. */
    int current=getdisk();
    for (int i=-1;i<26;++i) {
        if (i==current) continue;
        int drive=i<0 ? current : i;
        if (i>=0) {
            __dpmi_regs r={0};
            r.x.ax=0x4409;
            r.h.bl=(unsigned char)(drive+1);
            if (__dpmi_int(0x21,&r) || (r.x.flags&1)) continue;
        }
        char root[]="A:/";
        root[0]=(char)('A'+drive);
        if (!append(p,root,1)) return 0;
    }
    return 1;
}

static int join(char *out,const char *path,const char *name) {
    size_t n=strlen(path);
    int separator=n && path[n-1]!='/';
    if (n+separator+strlen(name)>=PATH_MAX) { errno=ENAMETOOLONG; return 0; }
    memcpy(out,path,n);
    if (separator) out[n++]='/';
    strcpy(out+n,name);
    return 1;
}

static void parent(char *path) {
    char *slash=strrchr(path,'/');
    if (!slash || !slash[1]) *path=0;
    else if (slash==path+2) slash[1]=0;
    else *slash=0;
}

static int read_folder(Folder *p) {
    if (!p->path[0]) return drives(p);
    int flags=__opendir_flags;
    __opendir_flags|=__OPENDIR_PRESERVE_CASE;
    DIR *d=opendir(p->path);
    __opendir_flags=flags;
    if (!d) return 0;
    int ok=append(p,"..",1);
    struct dirent *e;
    while (ok && (e=readdir(d))!=NULL) {
        if (!strcmp(e->d_name,".") || !strcmp(e->d_name,"..")) continue;
        int folder=e->d_type==DT_DIR;
        if (e->d_type==DT_UNKNOWN) {
            struct stat st;
            char path[PATH_MAX];
            if (!join(path,p->path,e->d_name) || stat(path,&st)) continue;
            folder=S_ISDIR(st.st_mode);
        }
        ok=append(p,e->d_name,folder);
    }
    closedir(d);
    if (ok && p->n>2) qsort(p->items+1,p->n-1,sizeof(Item),compare);
    return ok;
}

static void note(const char *message) {
    snprintf(ui.note,sizeof ui.note,"%s",message);
}

int panel_list(int side,int index) {
    Folder *old=ui.folder+side, next={0};
    if (index>=old->n) return -1;
    if (index>=0 && !old->items[index].folder) {
        panel_action(19,side,index);
        return -1;
    }
    if (index==-2 || (index>=0 && !strcmp(old->items[index].name,".."))) {
        strcpy(next.path,old->path);
        parent(next.path);
    } else if (index>=0) {
        if (!join(next.path,old->path,old->items[index].name)) {
            note(strerror(errno));
            return -1;
        }
    } else if (index==-1) strcpy(next.path,old->path);
    if (!read_folder(&next)) {
        note(strerror(errno));
        drop(&next);
        return -1;
    }
    drop(old);
    *old=next;
#ifdef LMX_DOS_SMOKE
    if (side==1 && index==0 && next.path[0]) ui.visited=1;
#endif
    return old->n;
}

int panel_open(void) {
    static int registered;
    if (ui.opened || (!registered && atexit(panel_close))) return 0;
    registered=1;
    if (!getcwd(ui.folder[0].path,sizeof ui.folder[0].path)) return 0;
    for (char *s=ui.folder[0].path;*s;++s) if (*s=='\\') *s='/';
    mouse_save();
#ifdef LMX_DOS_VIDEO
    if (!lmx_video_open(0,0)) { mouse_restore(); return 0; }
    ui.cols=(int)lmx_video_cols();
    ui.rows=(int)lmx_video_rows();
#else
    ui.cols=ScreenCols();
    ui.rows=ScreenRows();
    if (ui.cols<80 || ui.rows<20 || ui.cols>256 || ui.rows>100) {
        mouse_restore();
        return 0;
    }
#endif
    size_t bytes=ui.cols*ui.rows*sizeof(Cell);
    ui.cells=malloc(bytes);
    if (!ui.cells) {
#ifdef LMX_DOS_VIDEO
        lmx_video_close();
#endif
        mouse_restore();
        return 0;
    }
#ifndef LMX_DOS_VIDEO
    ui.saved=malloc(bytes);
    if (!ui.saved) { free(ui.cells); ui.cells=NULL; mouse_restore(); return 0; }
    ScreenRetrieve(ui.saved);
    __dpmi_regs r={0};
    r.x.ax=0x0f00;
    __dpmi_int(0x10,&r);
    r.x.ax=0x0300;
    __dpmi_int(0x10,&r);
    ui.shape=r.x.cx;
    r.x.ax=0x0100;
    r.x.cx=0x2000;
    __dpmi_int(0x10,&r);
#endif
    mouse_start();
    ui.opened=1;
    return 1;
}

int panel_rows(void) { return ui.rows-7; }

static void cell(int x,int y,unsigned char cp,unsigned char ink) {
    if ((unsigned)x<(unsigned)ui.cols && (unsigned)y<(unsigned)ui.rows)
        ui.cells[y*ui.cols+x]=(Cell){cp,ink};
}

static void field(int x,int y,int width,const char *text,unsigned char ink) {
    for (int i=0;i<width;++i) cell(x+i,y,*text ? (unsigned char)*text++ : ' ',ink);
}

static void rule(int x,int y,int width,unsigned left,unsigned right) {
    cell(x,y,left,0x1b);
    for (int i=1;i<width-1;++i) cell(x+i,y,205,0x1b);
    cell(x+width-1,y,right,0x1b);
}

void panel_begin(int side) {
    ui.active=side;
    for (int i=0;i<ui.cols*ui.rows;++i) ui.cells[i]=(Cell){' ',0x1b};
#ifdef LMX_DOS_VIDEO
    field(0,0,ui.cols,"  LMX Commander   FreeDOS   VGA / VESA",0x30);
#else
    field(0,0,ui.cols,"  LMX Commander   FreeDOS   Terminal",0x30);
#endif
#ifdef LMX_DOS_SMOKE
    ui.drawn=0;
#endif
}

void panel_draw(int side,int top,int focus) {
    Folder *p=ui.folder+side;
    int x=side*ui.cols/2,w=ui.cols/2,rows=panel_rows(),middle=x+w/2;
    p->top=top;
    rule(x,1,w,201,187);
    rule(x,ui.rows-4,w,204,185);
    rule(x,ui.rows-2,w,200,188);
    for (int y=2;y<ui.rows-2;++y) {
        if (y==ui.rows-4) continue;
        cell(x,y,186,0x1b);
        cell(x+w-1,y,186,0x1b);
        if (y<ui.rows-4) cell(middle,y,179,0x1b);
    }
    const char *path=p->path[0] ? p->path : "Drives";
    int length=(int)strlen(path);
    if (length>w-4) { path+=length-(w-4); length=w-4; }
    field(x+(w-length)/2,1,length,path,side==ui.active ? 0x30 : 0x1b);
    for (int c=0;c<2;++c) {
        int start=c ? middle+1 : x+1, size=(c ? x+w-1 : middle)-start;
        field(start+size/2-2,2,4,"Name",0x1e);
        for (int j=0;j<rows;++j) {
            int index=top+c*rows+j;
            if (index>=p->n) break;
            Item *item=p->items+index;
            unsigned ink=side==ui.active && focus==index ? 0x30 : item->folder ? 0x1f : 0x1b;
            field(start,3+j,size,item->name,ink);
        }
    }
    if (focus>=0 && focus<p->n) field(x+1,ui.rows-3,w-2,p->items[focus].name,0x1b);
    char count[40];
    int n=snprintf(count,sizeof count," %d / %d ",focus+1,p->n);
    field(x+(w-n)/2,ui.rows-2,n,count,0x1b);
#ifdef LMX_DOS_SMOKE
    ui.drawn|=1u<<side;
    if (focus<0 || focus>=p->n) ui.failed=1;
#endif
}

static void present(void) {
#ifdef LMX_DOS_VIDEO
    for (int y=0;y<ui.rows;++y)
        for (int x=0;x<ui.cols;++x) {
            Cell c=ui.cells[y*ui.cols+x];
            lmx_video_cell(x,y,c.cp,c.ink);
        }
    if (!lmx_video_present()) ui.failed=1;
#else
    ScreenUpdate(ui.cells);
#endif
}

static void present_panels(void) {
    Cell *p=mouse.shown ? ui.cells+mouse.y*ui.cols+mouse.x : NULL;
    if (p) p->ink^=0x77;
    present();
    if (p) p->ink^=0x77;
}

void panel_end(void) {
    field(0,ui.rows-1,ui.cols,ui.note[0] ? ui.note :
          " Tab Switch  F2 Drives  F3 View  F5 Copy  F6 Move  Ctrl+R Refresh  Esc Exit",
          ui.note[0] ? 0x4f : 0x30);
    ui.note[0]=0;
    present_panels();
#ifdef LMX_DOS_SMOKE
    if (ui.drawn!=3) ui.failed=1;
    ++ui.frames;
#endif
}

static int keypress(void) {
    while (!kbhit()) sched_yield();
    return getkey();
}

static int translate(int key) {
    switch (key) {
        case K_Up: return 1;
        case K_Down: return 2;
        case K_PageUp: return 3;
        case K_PageDown: return 4;
        case K_Home: return 5;
        case K_End: return 6;
        case K_Tab: return 9;
        case K_Return: return 10;
        case K_BackSpace: return 11;
        case K_Control_R: return 12;
        case K_Left: return 13;
        case K_Right: return 14;
        case K_F2: case K_Alt_F1: case K_Alt_F2: return 17;
        case K_Escape: case K_F10: return 18;
        case K_F3: return 19;
        case K_F5: return 20;
        case K_F6: return 21;
        default: return -1;
    }
}

int panel_event(int *side,int *index) {
    *side=*index=-1;
    if (ui.failed) return 18;
#ifdef LMX_DOS_SMOKE
    int hit_side=-1,hit_index=-1;
    mouse_poll(&hit_side,&hit_index);
    static const int script[]={K_Tab,K_Return,K_BackSpace,K_Tab,K_Escape};
    if (ui.step>=sizeof script/sizeof *script ||
        ui.active!=(ui.step>=1 && ui.step<=3)) { ui.failed=1; return 18; }
    return translate(script[ui.step++]);
#else
    for (;;) {
        while (!kbhit()) {
            int action=mouse_poll(side,index);
            if (action==0 && *side<0) {
                present_panels();
                if (ui.failed) return 18;
            } else if (action>=0) return action;
            sched_yield();
        }
        mouse.shown=0;
        mouse.previous_side=-1;
        int key=getkey(), action=translate(key);
        if (key==K_Alt_F1 || key==K_Alt_F2) *side=key==K_Alt_F2;
        if (action>=0) return action;
    }
#endif
}

#include "viewer.h"

/* Reserve a new path exclusively, even if both panes show the same folder.
   A move removes the source only after every write and close succeeded. */
static int transfer(const char *from,const char *to,int move) {
    int fd=open(from,O_RDONLY|O_BINARY);
    if (fd<0) { note(strerror(errno)); return 0; }
    int out=open(to,O_WRONLY|O_CREAT|O_EXCL|O_BINARY,0666);
    if (out<0) { note(strerror(errno)); close(fd); return 0; }
    static unsigned char block[8192];
    int n,ok=1;
    while ((n=read(fd,block,sizeof block))>0) {
        if (write(out,block,n)!=n) { ok=0; break; }
        sched_yield();
    }
    if (close(out) || n<0) ok=0;
    if (close(fd)) ok=0;
    if (!ok) {
        unlink(to);
        note("Copy failed. Source retained");
    } else if (move && unlink(from)) note("Copied. Could not remove source");
    return 1;
}

int panel_action(int key,int side,int index) {
    Folder *p=ui.folder+side,*other=ui.folder+1-side;
    if (index<0 || index>=p->n || p->items[index].folder) {
        note("Select a file");
        return 0;
    }
    char from[PATH_MAX],to[PATH_MAX];
    if (!join(from,p->path,p->items[index].name)) { note(strerror(errno)); return 0; }
    if (key==19) { view(from); return 0; }
    if (key!=20 && key!=21) return 0;
    if (!other->path[0]) { note("Open a destination directory first"); return 0; }
    if (!join(to,other->path,p->items[index].name)) { note(strerror(errno)); return 0; }
    field(0,ui.rows-2,ui.cols,to,0x1f);
    field(0,ui.rows-1,ui.cols,key==20 ? "Copy to this path?  Y confirms" :
          "Move to this path?  Y confirms",0x30);
    present();
    if (ui.failed) return 0;
    int answer=keypress();
    if (answer!='y' && answer!='Y') return 0;
    return transfer(from,to,key==21);
}

void panel_close(void) {
    if (!ui.opened) return;
#ifdef LMX_DOS_VIDEO
    lmx_video_close();
#else
    ScreenUpdate(ui.saved);
    free(ui.saved);
    __dpmi_regs r={0};
    r.x.ax=0x0100;
    r.x.cx=ui.shape;
    __dpmi_int(0x10,&r);
#endif
    mouse_restore();
    drop(&ui.folder[0]);
    drop(&ui.folder[1]);
    free(ui.cells);
#ifdef LMX_DOS_SMOKE
    if (!ui.failed && ui.step==5 && ui.frames==5 && ui.visited) {
        FILE *out=fopen("PANEL.OK","w");
        if (out) {
            fprintf(out,"LMX panels %dx%d %u frames Tab Enter Backspace Tab Esc OK\n",
                    ui.cols,ui.rows,ui.frames);
            fclose(out);
        }
    }
#endif
    memset(&ui,0,sizeof ui);
}
