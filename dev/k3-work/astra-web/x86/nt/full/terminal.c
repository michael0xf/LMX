/* NT 4 console host. One hidden, native console per local shell, shared only
   by our host and its child. The screen goes through Commander's normal VT
   reader, so Ctrl+O, the session book and resizing work in both front ends. */
#include "terminal.h"
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <wchar.h>

#define COLS 512
#define ROWS 256
#define QUEUE 4096
#define MAGIC 0x4c4d5834
typedef struct {
    DWORD magic;
    HANDLE owner;
    volatile LONG ready,stop,geometry,lock,changed;
    volatile LONG first,last;
    KEY_EVENT_RECORD keys[QUEUE];
    int width,height,x,y;
    CHAR_INFO cells[COLS*ROWS];
} Shared;
typedef struct {
    HANDLE host;
    Shared *sh;
    char *bytes;
    int used,pos;
} Terminal;
static Terminal terms[18];
int nt_tty_active(int slot){return slot>0 && slot<18 && terms[slot].sh!=NULL;}

static BOOL WINAPI control(DWORD reason){
    return reason==CTRL_C_EVENT || reason==CTRL_BREAK_EVENT;
}
static void resize(HANDLE out,LONG packed){
    COORD size={(SHORT)LOWORD(packed),(SHORT)HIWORD(packed)};
    CONSOLE_SCREEN_BUFFER_INFO info;
    if(!GetConsoleScreenBufferInfo(out,&info)) return;
    SMALL_RECT small={0,0,0,0};
    SetConsoleWindowInfo(out,TRUE,&small);
    COORD cursor=info.dwCursorPosition;
    if(cursor.X>=size.X) cursor.X=size.X-1;
    if(cursor.Y>=size.Y) cursor.Y=size.Y-1;
    SetConsoleCursorPosition(out,cursor);
    SetConsoleScreenBufferSize(out,size);
    COORD limit=GetLargestConsoleWindowSize(out);
    SMALL_RECT area={0,0,min(size.X,limit.X)-1,min(size.Y,limit.Y)-1};
    SetConsoleWindowInfo(out,TRUE,&area);
}
static void snapshot(HANDLE out,Shared *s,CHAR_INFO *tmp){
    CONSOLE_SCREEN_BUFFER_INFO info;
    if(!GetConsoleScreenBufferInfo(out,&info)) return;
    LONG size=s->geometry;
    int cols=min(info.dwSize.X,LOWORD(size)), rows=min(info.dwSize.Y,HIWORD(size));
    int x=info.dwCursorPosition.X, y=info.dwCursorPosition.Y;
    int left=max(x-cols+1,0), top=max(y-rows+1,0);
    if(cols<1 || cols>COLS || rows<1 || rows>ROWS) return;
    /* NT's console server limits the size of a single transfer. */
    for(int i=0;i<rows;i+=8){
        int n=min(8,rows-i);
        SMALL_RECT part={left,top+i,left+cols-1,top+i+n-1};
        if(!ReadConsoleOutputW(out,tmp+i*cols,(COORD){cols,n},(COORD){0,0},&part)) return;
    }
    if(InterlockedExchange(&s->lock,1)) return;
    size_t bytes=(size_t)cols*rows*sizeof(*tmp);
    if(s->width!=cols || s->height!=rows || s->x!=x-left || s->y!=y-top ||
       memcmp(s->cells,tmp,bytes)){
        memcpy(s->cells,tmp,bytes);
        s->width=cols; s->height=rows; s->x=x-left; s->y=y-top;
        s->changed=1;
    }
    InterlockedExchange(&s->lock,0);
}
static void feed(HANDLE in,Shared *s){
    for(int i=0;i<128 && s->first!=s->last;i++){
        LONG first=s->first;
        INPUT_RECORD pair[2]={{0}};
        pair[0].EventType=KEY_EVENT;
        pair[0].Event.KeyEvent=s->keys[first];
        pair[1]=pair[0];
        pair[1].Event.KeyEvent.bKeyDown=FALSE;
        DWORD mode,sent;
        /* A control event alone does not wake NT 4's ReadConsoleInput
           (e.g. PAUSE). Send the key record to raw readers as well. */
        if(pair[0].Event.KeyEvent.uChar.UnicodeChar==3 &&
           GetConsoleMode(in,&mode) && (mode&ENABLE_PROCESSED_INPUT)){
            GenerateConsoleCtrlEvent(CTRL_C_EVENT,0);
            /* NT 4 treats a synthetic ^C in cooked mode as a literal.
               Escape discards the pending line without submitting it. */
            if(mode&ENABLE_LINE_INPUT){
                for(int j=0;j<2;j++){
                    KEY_EVENT_RECORD *k=&pair[j].Event.KeyEvent;
                    k->wVirtualKeyCode=VK_ESCAPE;
                    k->uChar.UnicodeChar=27;
                    k->wVirtualScanCode=(WORD)MapVirtualKeyW(VK_ESCAPE,0);
                    k->dwControlKeyState=0;
                }
            }
        }
        if(!WriteConsoleInputW(in,pair,2,&sent) || !sent) return;
        InterlockedExchange(&s->first,(first+1)%QUEUE);
    }
}
static int serve(Shared *s){
    if(s->magic!=MAGIC || WaitForSingleObject(s->owner,0)!=WAIT_TIMEOUT) return 1;
    /* A GUI subsystem image has no console at startup. Its STARTUPINFO
       also specifies SW_HIDE for the console allocated here. */
    if(!GetConsoleCP() && !AllocConsole()) return 2;
    HANDLE in=CreateFileW(L"CONIN$",GENERIC_READ|GENERIC_WRITE,FILE_SHARE_READ|FILE_SHARE_WRITE,
                         NULL,OPEN_EXISTING,0,NULL);
    HANDLE out=CreateFileW(L"CONOUT$",GENERIC_READ|GENERIC_WRITE,FILE_SHARE_READ|FILE_SHARE_WRITE,
                          NULL,OPEN_EXISTING,0,NULL);
    if(in==INVALID_HANDLE_VALUE || out==INVALID_HANDLE_VALUE) return 3;
    WCHAR cmd[MAX_PATH+16],line[]=L"cmd.exe /d";
    UINT len=GetSystemDirectoryW(cmd,MAX_PATH);
    if(!len || len>=MAX_PATH) return 4;
    wcscpy(cmd+len,L"\\cmd.exe");
    LONG dims=s->geometry;
    resize(out,dims);
    if(!SetConsoleCtrlHandler(control,TRUE)) return 5;
    CHAR_INFO *tmp=calloc(COLS*ROWS,sizeof(*tmp));
    if(!tmp) return 6;
    PROCESS_INFORMATION proc={0};
    STARTUPINFOW si={0};
    si.cb=sizeof si;
    if(!CreateProcessW(cmd,line,NULL,NULL,FALSE,0,NULL,NULL,&si,&proc)){
        free(tmp);
        return 7;
    }
    CloseHandle(proc.hThread);
    InterlockedExchange(&s->ready,1);
    DWORD status=255;
    for(;;){
        if(s->stop || WaitForSingleObject(s->owner,0)!=WAIT_TIMEOUT){
            /* End only this terminal's command interpreter. */
            TerminateProcess(proc.hProcess,255);
            WaitForSingleObject(proc.hProcess,1000);
            break;
        }
        if(dims!=s->geometry){dims=s->geometry;resize(out,dims);}
        feed(in,s);
        snapshot(out,s,tmp);
        if(WaitForSingleObject(proc.hProcess,25)==WAIT_OBJECT_0){
            snapshot(out,s,tmp);
            GetExitCodeProcess(proc.hProcess,&status);
            break;
        }
    }
    CloseHandle(proc.hProcess);
    CloseHandle(out);
    CloseHandle(in);
    free(tmp);
    return (int)status;
}

int nt_commander_main(int argc,char **argv);
int main(int argc,char **argv){
    if(argc==3 && !strcmp(argv[1],"--nt-console")){
        char *end;
        HANDLE map=(HANDLE)(ULONG_PTR)strtoul(argv[2],&end,10);
        if(!map || *end) return 8;
        Shared *s=MapViewOfFile(map,FILE_MAP_ALL_ACCESS,0,0,sizeof *s);
        if(!s) return 9;
        CloseHandle(map);
        int code=serve(s);
        UnmapViewOfFile(s);
        return code;
    }
    /* An empty floppy or CD drive should report an I/O error to the panel.
       Otherwise NT displays a system-modal retry dialog for the entire VM. */
    SetErrorMode(SEM_FAILCRITICALERRORS);
    return nt_commander_main(argc,argv);
}

int nt_tty_size(int slot,int rows,int cols){
    if(!nt_tty_active(slot) || rows<1 || rows>ROWS || cols<1 || cols>COLS) return -1;
    InterlockedExchange(&terms[slot].sh->geometry,MAKELONG(cols,rows));
    return 0;
}
void nt_tty_stop(int slot){
    if(nt_tty_active(slot)) InterlockedExchange(&terms[slot].sh->stop,1);
}
void nt_tty_drop(int slot){
    if(!nt_tty_active(slot)) return;
    Terminal *t=terms+slot;
    UnmapViewOfFile(t->sh);
    free(t->bytes);
    memset(t,0,sizeof *t);
}
int nt_tty_open(int slot,const WCHAR *cwd,WCHAR *env,int rows,int cols,HANDLE *process,DWORD *pid){
    if(slot<1 || slot>17 || nt_tty_active(slot)) return -1;
    WCHAR exe[4096],args[4160];
    DWORD n=GetModuleFileNameW(NULL,exe,4096);
    if(!n || n>=4096) return -1;
    Terminal *t=terms+slot;
    SECURITY_ATTRIBUTES inherit={sizeof inherit,NULL,TRUE};
    HANDLE owner=NULL,map=CreateFileMappingW(INVALID_HANDLE_VALUE,&inherit,PAGE_READWRITE,0,sizeof(Shared),NULL);
    if(!map) return -1;
    Shared *s=MapViewOfFile(map,FILE_MAP_ALL_ACCESS,0,0,sizeof *s);
    t->sh=s;
    int result=-1;
    if(!s || nt_tty_size(slot,rows,cols)<0) goto done;
    HANDLE self=GetCurrentProcess();
    if(!DuplicateHandle(self,self,self,&owner,SYNCHRONIZE,TRUE,0)) goto done;
    s->magic=MAGIC;
    s->owner=owner;
    STARTUPINFOW si={0};
    PROCESS_INFORMATION pi={0};
    si.cb=sizeof si;
    si.dwFlags=STARTF_USESHOWWINDOW;
    si.wShowWindow=SW_HIDE;
    _snwprintf(args,4160,L"\"%ls\" --nt-console %lu",exe,(unsigned long)(ULONG_PTR)map);
    if(!CreateProcessW(exe,args,NULL,NULL,TRUE,CREATE_NEW_CONSOLE|CREATE_UNICODE_ENVIRONMENT,
                       env,cwd,&si,&pi)) goto done;
    CloseHandle(pi.hThread);
    DWORD start=GetTickCount();
    while(!s->ready && GetTickCount()-start<5000 && WaitForSingleObject(pi.hProcess,10)==WAIT_TIMEOUT){}
    if(!s->ready){
        nt_tty_stop(slot);
        CloseHandle(pi.hProcess);
        goto done;
    }
    t->host=*process=pi.hProcess;
    *pid=pi.dwProcessId;
    result=slot;
done:
    if(owner) CloseHandle(owner);
    CloseHandle(map);
    if(result<0) nt_tty_drop(slot);
    return result;
}

/* Translate a changed screen, never a command's bytes, to VT. Filter
   control cells and position rows explicitly to avoid wrapping at column N. */
static int sgr(int color,int base){
    /* The console orders the primary bits BGR and ANSI uses RGB. */
    return base+(color&8?60:0)+((color&1)<<2)+(color&2)+((color&4)>>2);
}
static void render(Terminal *t){
    Shared *s=t->sh;
    if(!s->changed || InterlockedExchange(&s->lock,1)) return;
    int cols=s->width,rows=s->height;
    if(cols>0 && cols<=COLS && rows>0 && rows<=ROWS){
        /* Allow a separate SGR (at most 9 bytes) and UTF-8 per cell. */
        char *buf=realloc(t->bytes,(size_t)(cols*12+24)*rows+64);
        if(buf){
            t->bytes=buf;
            char *p=buf;
            int ink=7;
            p+=sprintf(p,"\033[0;37;40m\033[2J");
            for(int y=0;y<rows;y++){
                CHAR_INFO *row=s->cells+y*cols;
                WCHAR line[COLS];
                int n=0;
                for(int x=0;x<cols;x++){
                    WCHAR c=row[x].Char.UnicodeChar;
                    if(c<32 || (c>=127 && c<160)) c=' ';
                    line[x]=c;
                    if(c!=' ' || (row[x].Attributes&0xf0)) n=x+1;
                }
                if(!n) continue;
                p+=sprintf(p,"\033[%d;1H",y+1);
                for(int x=0;x<n;){
                    int attr=row[x].Attributes&255;
                    if(attr!=ink){
                        p+=sprintf(p,"\033[%d;%dm",sgr(attr&15,30),sgr(attr>>4,40));
                        ink=attr;
                    }
                    int start=x++;
                    while(x<n && (row[x].Attributes&255)==attr) x++;
                    p+=WideCharToMultiByte(CP_UTF8,0,line+start,x-start,p,3*(x-start),NULL,NULL);
                }
            }
            p+=sprintf(p,"\033[0m\033[%d;%dH",s->y+1,s->x+1);
            t->used=(int)(p-buf);
            t->pos=0;
            s->changed=0;
        }
    }
    InterlockedExchange(&s->lock,0);
}
int nt_tty_read(int slot,char *data,int count){
    Terminal *t=terms+slot;
    if(t->pos==t->used) render(t);
    int n=min(count,t->used-t->pos);
    if(n<=0) return WaitForSingleObject(t->host,0)==WAIT_TIMEOUT?0:-1;
    memcpy(data,t->bytes+t->pos,n);
    t->pos+=n;
    return n;
}

static int special(const char *s,int n,WORD *vk){
    static const struct {char seq[6];WORD key;} codes[]={
        {"[A",VK_UP},{"[B",VK_DOWN},{"[C",VK_RIGHT},{"[D",VK_LEFT},
        {"[H",VK_HOME},{"[F",VK_END},{"[1~",VK_HOME},{"[4~",VK_END},
        {"[2~",VK_INSERT},{"[3~",VK_DELETE},{"[5~",VK_PRIOR},{"[6~",VK_NEXT},
        {"OP",VK_F1},{"OQ",VK_F2},{"OR",VK_F3},{"OS",VK_F4},
        {"[15~",VK_F5},{"[17~",VK_F6},{"[18~",VK_F7},{"[19~",VK_F8},
        {"[20~",VK_F9},{"[21~",VK_F10},{"[23~",VK_F11},{"[24~",VK_F12}
    };
    for(size_t i=0;i<sizeof codes/sizeof *codes;i++){
        int len=(int)strlen(codes[i].seq);
        if(n>=len && !memcmp(s,codes[i].seq,len)){*vk=codes[i].key;return len;}
    }
    return 0;
}
int nt_tty_write(int slot,const char *data,int count){
    Shared *s=terms[slot].sh;
    int i=0;
    while(i<count){
        LONG last=s->last,next=(last+1)%QUEUE;
        if(next==s->first) break;
        KEY_EVENT_RECORD key={0};
        key.bKeyDown=TRUE;
        key.wRepeatCount=1;
        WORD vk=0;
        WCHAR c=0;
        unsigned char b=data[i];
        int length=1;
        if(b==27 && (length+=special(data+i+1,count-i-1,&vk))>1){
            key.dwControlKeyState=ENHANCED_KEY;
        }else{
            if(b<128) c=b;
            else{
                length=b<224?2:b<240?3:4;
                if(length>count-i || !MultiByteToWideChar(CP_UTF8,0,data+i,length,&c,1)){
                    c=L'?';
                    length=min(length,count-i);
                }
            }
            if(c=='\r' || c=='\n'){vk=VK_RETURN;c='\r';}
            else if(c==8 || c==127){vk=VK_BACK;c=8;}
            else if(c==27) vk=VK_ESCAPE;
            else if(c==9) vk=VK_TAB;
            else if(c>0 && c<27){vk='A'+c-1;key.dwControlKeyState=LEFT_CTRL_PRESSED;}
            else{
                SHORT scan=VkKeyScanW(c);
                if(scan!=-1){
                    vk=LOBYTE(scan);
                    if(HIBYTE(scan)&1) key.dwControlKeyState|=SHIFT_PRESSED;
                }
            }
        }
        key.uChar.UnicodeChar=c;
        key.wVirtualKeyCode=vk;
        key.wVirtualScanCode=(WORD)MapVirtualKeyW(vk,0);
        s->keys[last]=key;
        InterlockedExchange(&s->last,next);
        i+=length;
    }
    return i;
}
