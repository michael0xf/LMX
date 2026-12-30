#ifndef NC_TABLE_INPUT_H
#define NC_TABLE_INPUT_H
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#if !defined(NC_GUI) && !defined(_WIN32)
#include <port_linux.h>
#endif

/* Device boundary. Hand the whole clipboard to L2 in one event, including
 * tabs and newlines. Never put pasted bytes back on the command key queue. */
typedef struct { char text[8192]; } NcTableBuffer;
typedef struct { char text[1024]; } NcTableLine;
int nc_table_active;
int nc_panel_zoom;
static char *nc_table_paste;
int nc_table_clipboard(const char *text) {
    if (!nc_table_active) return 0;
    free(nc_table_paste);
    nc_table_paste=text ? strdup(text) : NULL;
    return nc_table_paste ? 1815 : 1816;
}
#if !defined(NC_GUI) && !defined(_WIN32) && defined(LMX_COMMANDER_LINUX_H)
static int nc_table_bracket(int byte) {
    static size_t cap,used;
    static int error;
    static char last[6];
    if (byte<0) {
        free(nc_table_paste); nc_table_paste=NULL;
        used=cap=0; error=0;
        memset(last,0,sizeof last);
        return 0;
    }
    memmove(last,last+1,5);
    last[5]=(char)byte;
    if (!byte) error=1;
    if (!error && used>=cap) {
        size_t n=cap ? cap*2 : 4096;
        char *next=n>67108864 ? NULL : realloc(nc_table_paste,n);
        if (next) { nc_table_paste=next; cap=n; }
        else error=1;
    }
    if (!error) nc_table_paste[used++]=(char)byte;
    if (memcmp(last,"\033[201~",6)) return 0;
    if (error) return 1816;
    nc_table_paste[used-6]=0;
    return 1815;
}
#endif
static void nc_panel_motion(int on) {
#if !defined(NC_GUI) && !defined(_WIN32) && defined(LMX_COMMANDER_LINUX_H)
    if (!nc_plain) fputs(on ? "\033[?1002h" : "\033[?1002l\033[?1000h",stdout);
#else
    (void)on;
#endif
}
static void nc_table_focus(int on) {
#if !defined(NC_GUI) && !defined(_WIN32) && defined(LMX_COMMANDER_LINUX_H)
    if (on) nc_bracket=nc_table_bracket;
    else if (nc_bracket==nc_table_bracket) nc_bracket=NULL;
    if (on!=nc_table_active && (on || !nc_bracket) && !nc_plain)
        fputs(on ? "\033[?2004h" : "\033[?2004l",stdout);
#endif
    nc_table_active=on;
}
static void nc_table_drop(void) {
    free(nc_table_paste); nc_table_paste=NULL;
}
#ifdef NC_GUI
void nc_table_publish(const char *text);
#elif defined(_WIN32)
#include <windows.h>
static void nc_table_publish(const char *text) {
    DWORD mode;
    HWND owner=GetConsoleWindow();
    if (!text || !owner || !GetConsoleMode(GetStdHandle(STD_OUTPUT_HANDLE),&mode)) return;
    /* CF_UNICODETEXT includes a final NUL and uses CRLF. Prepare the whole
       block before opening the clipboard so conversion errors leave it intact. */
    int n=MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,text,-1,NULL,0);
    if (n<=0) return;
    SIZE_T length=(SIZE_T)n;
    for (const char *p=text;*p;p++)
        if (*p=='\n' && (p==text || p[-1]!='\r')) length++;
    HGLOBAL block=GlobalAlloc(GMEM_MOVEABLE,length*sizeof(WCHAR));
    if (!block) return;
    WCHAR *wide=(WCHAR *)GlobalLock(block);
    if (!wide) { GlobalFree(block); return; }
    int ok=MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,text,-1,wide,n)==n;
    if (ok && length>(SIZE_T)n) {
        while (n) {
            WCHAR ch=wide[--n];
            wide[--length]=ch;
            if (ch=='\n' && (!n || wide[n-1]!='\r')) wide[--length]='\r';
        }
    }
    GlobalUnlock(block);
    if (ok && OpenClipboard(owner)) {
        if (EmptyClipboard() && SetClipboardData(CF_UNICODETEXT,block))
            block=NULL; /* The clipboard now owns the allocation. */
        CloseClipboard();
    }
    if (block) GlobalFree(block);
}
#else
#include <unistd.h>
#include <mbedtls/base64.h>
/* Only explicit Copy commands call this port. The terminal must be active
   and in the foreground. Do not emit an OSC into pipes or plain transcripts. */
static void nc_table_publish(const char *text) {
    if (!text || !nc_raw || nc_plain || !isatty(STDOUT_FILENO) ||
        tcgetpgrp(STDOUT_FILENO)!=getpgrp()) return;
    const unsigned char *src=(const unsigned char *)text;
    size_t left=strlen(text);
    fputs("\033]52;c;",stdout);
    /* Whole triples keep padding confined to the last block. */
    while (left) {
        unsigned char chunk[4097];
        size_t used=0,n=left<3072 ? left : 3072;
        if (mbedtls_base64_encode(chunk,sizeof chunk,&used,src,n) ||
            fwrite(chunk,1,used,stdout)!=used) break;
        src+=n;
        left-=n;
    }
    fputc('\a',stdout);
    fflush(stdout);
}
#endif
#endif
