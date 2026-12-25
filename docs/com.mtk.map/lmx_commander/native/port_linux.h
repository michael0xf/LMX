/* Linux terminal device. No commands, panel policy or implicit shell here. */
#ifndef LMX_COMMANDER_LINUX_H
#define LMX_COMMANDER_LINUX_H
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stdlib.h>
#include <locale.h>
#include <wchar.h>
#include <dirent.h>
#include <sys/ioctl.h>
#include <sys/stat.h>
#include <termios.h>
#include <signal.h>
#include <unistd.h>
#include <poll.h>
#include <fcntl.h>
#include <errno.h>
#include "assets.h"

static struct termios nc_saved;
static volatile sig_atomic_t nc_stopped;
static int nc_raw, nc_rows, nc_cols, nc_px, nc_py, nc_mouse_x, nc_mouse_y;
static char nc_keys[8];

static char *nc_asset(int i) { return (char *)(i ? nc_menus_doc : nc_layout_doc); }
static void nc_quit_signal(int sig) { nc_stopped = sig; }
static void nc_restore(void) {
    if (!nc_raw) return;
    nc_raw=0;
    fputs("\033[?1006l\033[?1000l\033[m\033[?25h\033[?7h\033[?1049l",stdout);
    fflush(stdout);
    tcsetattr(0,TCSANOW,&nc_saved);
}
static int nc_geometry(void) {
    struct winsize z;
    if (ioctl(0,TIOCGWINSZ,&z)<0) return 0;
    if (!z.ws_col || !z.ws_row) return 0;
    if (nc_cols==z.ws_col && nc_rows==z.ws_row && nc_px==z.ws_xpixel && nc_py==z.ws_ypixel) return 0;
    nc_cols=z.ws_col; nc_rows=z.ws_row; nc_px=z.ws_xpixel; nc_py=z.ws_ypixel;
    return 1;
}
static int nc_enter(void) {
    struct termios t;
    if (!isatty(1) || tcgetattr(0,&nc_saved)<0) return 0;
    if (!setlocale(LC_CTYPE,"") || MB_CUR_MAX<4) setlocale(LC_CTYPE,"C.UTF-8");
    t=nc_saved;
    t.c_lflag &= ~(ECHO|ICANON|IEXTEN|ISIG);
    t.c_iflag &= ~(IXON|ICRNL|INLCR|IGNCR|ISTRIP);
    t.c_cc[VMIN]=1; t.c_cc[VTIME]=0;
    if (tcsetattr(0,TCSANOW,&t)) return 0;
    nc_raw=1; atexit(nc_restore);
    signal(SIGTERM,nc_quit_signal); signal(SIGHUP,nc_quit_signal);
    signal(SIGINT,nc_quit_signal); signal(SIGPIPE,SIG_IGN);
    nc_cols=80; nc_rows=24; nc_geometry();
    fputs("\033[?1049h\033[?7l\033[?1000h\033[?1006h",stdout);
    return 1;
}
/* POSIX often reports only cells. Assume 1:2 cells unless both dimensions are known. */
static int nc_pixels_x(void) { return nc_px && nc_py?nc_px:nc_cols; }
static int nc_pixels_y(void) { return nc_px && nc_py?nc_py:2*nc_rows; }
static int nc_height(void) { return nc_rows; }
static int nc_width(void) { return nc_cols; }
static int nc_mx(void) { return nc_mouse_x; }
static int nc_my(void) { return nc_mouse_y; }
static char *nc_keytext(void) { return nc_keys; }
static void nc_begin(void) { fputs("\033[?25l\033[37;44m\033[H\033[2J",stdout); }
static void nc_end(int y,int x) {
    if(y>=0 && y<nc_rows && x>=0 && x<nc_cols)
        printf("\033[%d;%dH\033[?25h",y+1,x+1);
    fflush(stdout);
}
/* Never emit control sequences from names, documents or child output. */
static int nc_cells(const char *s,int width,int write_out) {
    mbstate_t state={0};
    int used=0;
    while(s && *s && used<width) {
        wchar_t ch;
        size_t n=mbrtowc(&ch,s,MB_CUR_MAX,&state);
        int w;
        if(n==(size_t)-1 || n==(size_t)-2 || !n) {
            memset(&state,0,sizeof state); n=1; w=-1;
        } else w=wcwidth(ch);
        if(w<0) { if(write_out) putchar('?'); used++; }
        else {
            if(used+w>width) break;
            if(write_out) fwrite(s,1,n,stdout);
            used+=w;
        }
        s+=n;
    }
    return used;
}
static int nc_length(const char *s) { return nc_cells(s,65535,0); }
static void nc_put(int y,int x,int width,int color,const char *s) {
    static const char *colors[]={"96;44","30;46","93;44","97;40","30;43","97;41","90;44","92;44","97;46","95;44"};
    int n;
    if(y<0 || y>=nc_rows || x<0 || x>=nc_cols || width<=0) return;
    if(width>nc_cols-x) width=nc_cols-x;
    printf("\033[%d;%dH\033[%sm",y+1,x+1,colors[(unsigned)color%10]);
    n=nc_cells(s,width,1);
    while(n++<width) putchar(' ');
}
static int nc_byte(int wait) {
    unsigned char ch;
    struct pollfd p={0,POLLIN,0};
    if(poll(&p,1,wait)<=0) return -1;
    if(read(0,&ch,1)==1) return ch;
    nc_stopped=1; return -1;
}
static int nc_read(int wait) {
    int k,n=0,i,alt=0;
    char seq[64];
    const char *codes[]={"OP","OQ","OR","OS","[15~","[17~","[18~","[19~","[20~","[21~",
       "[A","[B","[5~","[6~","[H","[F","[D","[C","[2~","[3~","[Z"};
    nc_keys[0]=0;
    if(nc_stopped) return -1;
    if(nc_geometry()) return 1201;
    k=nc_byte(wait);
    if(k<0) return 0;
    if(k==27) {
        k=nc_byte(38);
        if(k<0) return 27;
        if(k=='[' || k=='O') {
            seq[n++]=(char)k;
            while(n<62 && (k=nc_byte(35))>=0) {
                seq[n++]=(char)k;
                if(k>=64 && k<=126 && !(n==2 && k=='[')) break;
            }
            seq[n]=0;
            if(n>3 && seq[1]=='<') {
                int b,x,y;
                if(k!='M' || sscanf(seq+2,"%d;%d;%d",&b,&x,&y)!=3) return 0;
                if(x<1 || x>nc_cols || y<1 || y>nc_rows) return 0;
                nc_mouse_x=x-1; nc_mouse_y=y-1;
                return (b&64)?(b&1?1204:1203):1202;
            }
            for(i=0;i<21;i++) if(!strcmp(seq,codes[i])) return i<10?1001+i:1091+i;
            if(n==4 && !strncmp(seq,"[1",2) && seq[2]>='1' && seq[2]<='4' && k=='~') return 1000+seq[2]-'0';
            if(!strcmp(seq,"[1~") || !strcmp(seq,"OH")) return 1105;
            if(!strcmp(seq,"[4~") || !strcmp(seq,"OF")) return 1106;
            if(seq[0]=='O' && k>='A' && k<='D') return k=='A'?1101:k=='B'?1102:k=='C'?1108:1107;
            return 0;
        }
        alt=1;
    }
    if(k==127) return 8;
    if(k<32) return k;
    if(alt) return 1300+(k>='A' && k<='Z'?k+32:k);
    n=k<128?1:k<224?2:k<240?3:4;
    nc_keys[0]=(char)k;
    for(i=1;i<n;i++) {
        int b=nc_byte(50);
        if(b<128 || b>191) return 0;
        nc_keys[i]=(char)b;
    }
    nc_keys[n]=0;
    return 2000;
}
#endif
