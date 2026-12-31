/* One DOS loader. Only the no-argument, interactive presentation differs.
   Keep the loader in charge of the catalogue, plans and installation. */
#include <dpmi.h>
#include <keys.h>
#include <pc.h>
#include <stdio.h>
#include <string.h>
#include <sys/fsext.h>
#include <unistd.h>
#include <time.h>
#ifdef LMX_DOS_VIDEO
#include "../video/video.h"
#endif

int lmx_loader_main(int argc, char **argv);

enum Action { LIST, CHECK, PLAN, INSTALL, UPDATE, REMOVE, HELP, ABOUT, COUNT };
static const char *const labels[COUNT]={
    "Available modules", "Check signed list", "Preview installation", "Install via HTTPS",
    "Refresh list via HTTPS", "Remove installed module", "Command reference", "About LMX"
};
static int cols,rows;
#ifndef LMX_DOS_VIDEO
static unsigned short saved[100*60],cells[100*60],shape;
#endif

static void close_screen(void) {
#ifdef LMX_DOS_VIDEO
    lmx_video_close();
#else
    ScreenUpdate(saved);
    __dpmi_regs r={0};
    r.x.ax=0x0100;
    r.x.cx=shape;
    __dpmi_int(0x10,&r);
#endif
}

static int open_screen(void) {
#ifdef LMX_DOS_VIDEO
    if (!lmx_video_open(0,0)) return 0;
    cols=lmx_video_cols();
    rows=lmx_video_rows();
    if (cols<80 || rows<24) { lmx_video_close(); return 0; }
#else
    cols=ScreenCols();
    rows=ScreenRows();
    if (cols<80 || cols>100 || rows<24 || rows>60) return 0;
    ScreenRetrieve(saved);
    __dpmi_regs r={0};
    r.x.ax=0x0f00;
    __dpmi_int(0x10,&r);
    r.x.ax=0x0300;
    __dpmi_int(0x10,&r);
    shape=r.x.cx;
    r.x.ax=0x0100;
    r.x.cx=0x2000;
    __dpmi_int(0x10,&r);
#endif
    return 1;
}

static void field(int x,int y,int width,const char *s,int color) {
    for (int i=0;i<width;i++) {
        unsigned char ch=*s ? (unsigned char)*s++ : ' ';
#ifdef LMX_DOS_VIDEO
        lmx_video_cell(x+i,y,ch,color);
#else
        cells[y*cols+x+i]=(color<<8)|ch;
#endif
    }
}

static int present(void) {
#ifdef LMX_DOS_VIDEO
    return lmx_video_present();
#else
    ScreenUpdate(cells);
    return 1;
#endif
}

/* The DJGPP stream hooks only live during interactive calls. This also
   works on a read-only disk and doesn't create a temporary output file. */
static char output[65536];
static size_t length;
static int capture(__FSEXT_Fnumber op,int *result,va_list args) {
    if (op!=__FSEXT_write) return 0;
    (void)va_arg(args,int);
    const char *s=va_arg(args,const char *);
    size_t n=va_arg(args,size_t);
    *result=n;
    size_t room=sizeof output-length-1;
    if (n>room) n=room;
    memcpy(output+length,s,n);
    length+=n;
    output[length]=0;
    return 1;
}

static int execute(char **words) {
    int argc=0;
    while (words[argc]) argc++;
    length=0;
    output[0]=0;
    fflush(NULL);
    __FSEXT_Function *out=__FSEXT_get_function(1),*err=__FSEXT_get_function(2);
    __FSEXT_set_function(1,capture);
    __FSEXT_set_function(2,capture);
    int rc=lmx_loader_main(argc,words);
    fflush(NULL);
    __FSEXT_set_function(1,out);
    __FSEXT_set_function(2,err);
    if (length==sizeof output-1) strcpy(output+length-5,"\n...\n");
    return rc;
}

static int lines(int top) {
    const unsigned char *p=(const unsigned char *)output;
    int line=0;
    while (*p) {
        char text[101];
        int n=0;
        while (*p && *p!='\n' && n<cols-4) {
            unsigned char ch=*p++;
            if (ch=='\r') continue;
            if (ch<32) ch=' ';
            if (ch>=128) {
                ch='-';
                while ((*p&192)==128) p++;
            }
            text[n++]=ch;
        }
        if (*p=='\n') p++;
        text[n]=0;
        if (line>=top && line-top<rows-11) field(2,9+line-top,cols-4,text,0x1f);
        line++;
    }
    return line;
}

static int draw(int action,int top,const char *module,const char *status,const char *hint) {
    field(0,0,cols," LMX Compact    FreeDOS x86",0x30);
    for (int y=1;y<rows-1;y++) field(0,y,cols,"",0x1b);
    for (int i=0;i<COUNT;i++)
        field(2+(i%2)*(cols/2),2+i/2,cols/2-4,labels[i],i==action ? 0x30 : 0x1f);
    field(2,6,16,"Module  Version",0x1e);
    field(19,6,cols-21,module,0x1f);
    field(0,8,cols,status,0x31);
    int count=lines(top);
    field(0,rows-1,cols,hint,0x30);
    return present() ? count : -1;
}

static int edit(int action,char *module) {
    char next[64]="";
    size_t n=0;
    for (;;) {
        next[n]='_'; next[n+1]=0;
        if (draw(action,0,next," Enter module name and version, separated by a space",
                 " Enter  Accept     Esc  Cancel")<0) return 0;
        int c=getkey();
        if (c==K_Escape) return 0;
        if (c==K_BackSpace && n) n--;
        if (c==K_Return) {
            next[n]=0;
            char *v=strchr(next,' ');
            if (v && v!=next && v[1] && !strchr(v+1,' ')) {
                strcpy(module,next);
                return 1;
            }
        }
        if (c>=33 && c<=126 && n<sizeof next-2) next[n++]=c;
        if (c==' ' && n && n<sizeof next-2 && !strchr(next,' ')) next[n++]=c;
    }
}

static int run(char *program,int action,const char *module,int apply) {
    char parts[64];
    strcpy(parts,module);
    char *version=strchr(parts,' ');
    *version++=0;
    char *consent=apply ? "--yes" : NULL;
    char *args[]={program,"install",NULL,NULL,NULL,NULL,NULL,NULL};
    switch (action) {
    case LIST: args[2]="list"; break;
    case CHECK: args[1]="check"; break;
    case HELP: args[2]="--help"; break;
    case ABOUT: args[1]="about"; break;
    case UPDATE: args[2]="list"; args[3]="--online"; args[4]=consent; break;
    default:
        args[2]=action==REMOVE ? "remove" : "add";
        args[3]=parts;
        args[4]=version;
        if (action==REMOVE) args[5]=consent;
        else { args[5]="--online"; args[6]=consent; }
    }
    return execute(args);
}

int main(int argc,char **argv) {
    if (argc!=1 || !isatty(0) || !isatty(1)) return lmx_loader_main(argc,argv);
    if (!open_screen()) { fputs("Cannot open display. Try LMX install --help.\n",stderr); return 1; }
    int action=LIST,top=0,rc=0,last=0;
    uclock_t previous=0;
    char module[64]="toy 1";
    const char *status=" Signed catalogue";
    strcpy(output,"Enter shows the local list. F2 selects a module and version.\n"
                  "Network access and changes require confirmation.\n"
                  "For a local source use LMX install add NAME VERSION --from DIR in DOS.");
    for (;;) {
        int count=draw(action,top,module,status,
                       " Arrows  Select    Enter  Open    F2  Module    PgUp/PgDn  Scroll    Esc  Exit");
        if (count<0) { rc=1; break; }
        int k=getxkey();
        if (k>=K_EHome && k<=K_EDelete) k-=K_EHome-K_Home;
        /* Some BIOSes echo the same cursor scan code on key release.
           Coalesce that pair, never ordinary input in the module editor. */
        uclock_t now=uclock();
        if (k>=K_Home && k<=K_PageDown && last==k &&
            now-previous < UCLOCKS_PER_SEC/15) continue;
        last=k;
        previous=now;
        if (k==K_Escape || k==K_F10) break;
        if (k==K_Right || k==K_Left) action^=1;
        if (k==K_Tab) action=(action+1)%COUNT;
        if (k==K_Down) action=(action+2)%COUNT;
        if (k==K_Up) action=(action+COUNT-2)%COUNT;
        if (k==K_PageDown && top+rows-11<count) top+=rows-11;
        if (k==K_PageUp && top>0) top-=rows-11;
        if (k==K_F2 && edit(action,module)) action=PLAN;
        if (k!=K_Return) continue;
        top=0;
        int modify=action==INSTALL || action==UPDATE || action==REMOVE;
        for (int apply=0;apply<=modify;apply++) {
            output[0]=0;
            if (draw(action,0,module,labels[action]," Working...")<0) { rc=1; break; }
            rc=run(argv[0],action,module,apply);
            status=rc ? " Command failed" : labels[action];
            if (rc || !modify || apply) break;
            if (draw(action,0,module,status,
                     " Apply the plan shown above?    Y  Confirm    Any other key  Cancel")<0) { rc=1; break; }
            int answer=getkey();
            if (answer!='Y' && answer!='y') { status=" Cancelled"; break; }
        }
    }
    close_screen();
    return rc;
}
