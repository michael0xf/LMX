#ifndef LMX_MACHINE_PAIR_H
#define LMX_MACHINE_PAIR_H
#include <port_wwm_connect.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#ifdef _WIN32
#include <port_tree_keys.h>
typedef int PairLength;
#else
#include <signal.h>
#include <sys/stat.h>
typedef socklen_t PairLength;
#endif

/* The pairing utility is a single foreground session. No daemon, DNS
   search, retries or fallback. Commander never starts a listener itself. */
static int pair_owner, pair_port, pair_local;
static char *pair_ip,*pair_path;
static char pair_slot[6]="1.pub";
static LmxWwmSocket pair_socket=LMX_WWM_INVALID;
static uint32_t pair_start;

static int pair_configure(int argc,char **argv) {
    pair_owner=!strcmp(argv[1],"offer");
    if (!pair_owner && (strcmp(argv[1],"join") || argc!=5)) return 0;
    if (pair_owner) {
        if (argc==6 && (strlen(argv[5])!=1 || *argv[5]<'2' || *argv[5]>'5')) return 0;
        pair_slot[0]=argc==6?*argv[5]:'2';
    }
    pair_path=argv[2]; pair_ip=argv[3];
    if (!*pair_path || !*pair_ip || !*argv[4] || strlen(argv[4])>5 ||
        strspn(argv[4],"0123456789")!=strlen(argv[4])) return 0;
    pair_port=atoi(argv[4]);
    return pair_port<=65535 && (pair_owner || pair_port>0);
}
static int pair_interactive(void) {
#ifdef _WIN32
    DWORD mode;
    return GetConsoleMode(GetStdHandle(STD_OUTPUT_HANDLE),&mode) &&
           GetConsoleMode(GetStdHandle(STD_INPUT_HANDLE),&mode) &&
           (mode&ENABLE_LINE_INPUT) && (mode&ENABLE_PROCESSED_INPUT);
#else
    return isatty(0) && isatty(1);
#endif
}
static int pair_absent(void) {
#ifdef _WIN32
    WCHAR path[MAX_PATH];
    return MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,pair_path,-1,path,MAX_PATH) &&
           GetFileAttributesW(path)==INVALID_FILE_ATTRIBUTES && GetLastError()==ERROR_FILE_NOT_FOUND;
#else
    struct stat st;
    return lstat(pair_path,&st) && errno==ENOENT;
#endif
}
static int pair_nonblock(LmxWwmSocket fd) {
#ifdef _WIN32
    u_long mode=1;
    return ioctlsocket(fd,FIONBIO,&mode)==0;
#else
    return fcntl(fd,F_SETFD,FD_CLOEXEC)==0 && fcntl(fd,F_SETFL,O_NONBLOCK)==0;
#endif
}
static LmxWwmSocket pair_accept(void) {
    LmxWwmSocket fd=LMX_WWM_INVALID, peer=LMX_WWM_INVALID;
    /* getaddrinfo fills platform-specific sockaddr lengths, including BSD. */
    LmxWwmAddress *addr=lmx_wwm_resolve(pair_ip,pair_port?pair_port:1);
    if (!addr) return peer;
    int v4=addr->ai_family==AF_INET;
    if (!pair_port) {
        if (v4) ((struct sockaddr_in *)addr->ai_addr)->sin_port=0;
        else ((struct sockaddr_in6 *)addr->ai_addr)->sin6_port=0;
    }
    fd=socket(addr->ai_family,SOCK_STREAM,IPPROTO_TCP);
    if (fd==LMX_WWM_INVALID || !pair_nonblock(fd)) goto done;
#ifdef _WIN32
    int exclusive=1;
    if (setsockopt(fd,SOL_SOCKET,SO_EXCLUSIVEADDRUSE,(const char *)&exclusive,sizeof exclusive)) goto done;
#endif
    PairLength len=(PairLength)addr->ai_addrlen;
    if (bind(fd,addr->ai_addr,len) || listen(fd,1) || getsockname(fd,addr->ai_addr,&len)) goto done;
    pair_port=ntohs(v4?((struct sockaddr_in *)addr->ai_addr)->sin_port:
                       ((struct sockaddr_in6 *)addr->ai_addr)->sin6_port);
    printf("Listening %s %d for 120 seconds\n",pair_ip,pair_port);
    if (fflush(stdout) || !lmx_wwm_wait(fd,0,lmx_wwm_ms(),120000,NULL)) goto done;
    peer=accept(fd,NULL,NULL);
    if (peer!=LMX_WWM_INVALID && !pair_nonblock(peer)) {
        lmx_wwm_close(peer);
        peer=LMX_WWM_INVALID;
    }
done:
    if (fd!=LMX_WWM_INVALID) lmx_wwm_close(fd);
    freeaddrinfo(addr);
    return peer;
}
static int pair_connect(void) {
    if (lmx_wwm_host(pair_ip,NULL)<4) return 0;
    pair_socket=pair_owner?pair_accept():lmx_wwm_connect(pair_ip,pair_port,lmx_wwm_ms(),NULL);
    pair_start=lmx_wwm_ms();
    return pair_socket!=LMX_WWM_INVALID;
}
static int pair_transfer(unsigned char *bytes,int length,int writing,int timeout) {
    while (length>0) {
        if (!lmx_wwm_wait(pair_socket,writing,pair_start,(uint32_t)timeout,NULL)) return 0;
        int n=writing?(int)send(pair_socket,(const char *)bytes,length,0):
                      (int)recv(pair_socket,(char *)bytes,length,0);
        if (n==0) return 0;
        if (n<0) {
#ifdef _WIN32
            int e=WSAGetLastError();
            if (e==WSAEINTR || e==WSAEWOULDBLOCK) continue;
#else
            if (errno==EINTR || errno==EAGAIN || errno==EWOULDBLOCK) continue;
#endif
            return 0;
        }
        bytes+=n; length-=n;
    }
    return 1;
}
/* An expired answer is of no use, even if the user leaves stdin idle. */
static int pair_answer(char *out) {
    if (fflush(stdout) || !pair_interactive()) return 0;
#ifdef _WIN32
    WCHAR text[32];
    DWORD n;
    if (!ReadConsoleW(GetStdHandle(STD_INPUT_HANDLE),text,32,&n,NULL) || n<2 ||
        text[n-2]!='\r' || text[n-1]!='\n') return 0;
    for (DWORD i=0;i<n-2;++i) {
        if (!text[i] || text[i]>127) return 0;
        out[i]=(char)text[i];
    }
    out[n-2]=0;
#else
    if (!fgets(out,32,stdin)) return 0;
    char *end=strchr(out,'\n');
    if (!end) return 0;
    *end=0;
#endif
    return lmx_wwm_ms()-pair_start<120000;
}
#endif
