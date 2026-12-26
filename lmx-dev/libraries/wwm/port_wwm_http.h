#ifndef LMX_WWM_HTTP_H
#define LMX_WWM_HTTP_H
#include <port_wwm_connect.h>
#include <stdlib.h>
#ifdef _WIN32
#define lmx_wwm_compare _stricmp
static int lmx_wwm_again(void) {
    int e=WSAGetLastError();
    return e==WSAEINTR || e==WSAEWOULDBLOCK;
}
#else
#include <strings.h>
#define lmx_wwm_compare strcasecmp
static int lmx_wwm_again(void) {
    return errno==EINTR || errno==EAGAIN || errno==EWOULDBLOCK;
}
#endif

enum { LMX_WWM_HEADER=16384 };

typedef struct {
    uint32_t start, connected;
    LmxWwmFlag sending, released;
} LmxWwmTransfer;

/* The http.lm2 server closes after one response. Read through EOF so a
   second response or a longer body cannot be mistaken for a valid frame. */
static char *lmx_wwm_body(char *text,size_t size,size_t maximum) {
    char *end=strstr(text,"\r\n\r\n"), *line=text;
    size_t length=0;
    int media=0, closing=0;
    if (!end || (size_t)(end+4-text)>LMX_WWM_HEADER) return NULL;
    while (line<=end) {
        char *next=strstr(line,"\r\n");
        if (!next || next>end) return NULL;
        for (char *p=line;p<next;++p)
            if ((unsigned char)*p<32 || (unsigned char)*p>126) return NULL;
        *next=0;
        if (line==text) {
            if (strncmp(line,"HTTP/1.1 200 ",13)) return NULL;
        } else {
            char *value=strchr(line,':');
            if (!value || value==line) return NULL;
            *value++=0;
            if (strspn(line,"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-")!=strlen(line))
                return NULL;
            while (*value==' ') ++value;
            if (!lmx_wwm_compare(line,"Content-Length")) {
                if (length || !*value) return NULL;
                for (;*value;++value) {
                    if (*value<'0' || *value>'9') return NULL;
                    length=length*10+(*value-'0');
                    if (length>maximum) return NULL;
                }
                if (!length) return NULL;
            } else if (!lmx_wwm_compare(line,"Content-Type")) {
                if (media++ || lmx_wwm_compare(value,"application/lmx")) return NULL;
            } else if (!lmx_wwm_compare(line,"Connection")) {
                if (closing++ || lmx_wwm_compare(value,"close")) return NULL;
            } else if (!lmx_wwm_compare(line,"Transfer-Encoding") || !lmx_wwm_compare(line,"Upgrade"))
                return NULL;
        }
        line=next+2;
    }
    if (!media || !length || length!=size-(size_t)(end+4-text)) return NULL;
    memmove(text,end+4,length+1);
    return text;
}

static int lmx_wwm_write(LmxWwmTransfer *op,LmxWwmSocket fd,const char *text,uint32_t limit) {
    size_t left=strlen(text);
    int flags=0;
#ifdef MSG_NOSIGNAL
    flags=MSG_NOSIGNAL;
#endif
    while (left && lmx_wwm_wait(fd,1,op->connected,limit,&op->released)) {
        int n=(int)send(fd,text,(int)left,flags);
        if (n<0 && lmx_wwm_again()) continue;
        if (n<=0) return 0;
        text+=n;
        left-=n;
    }
    return left==0;
}

static char *lmx_wwm_read(LmxWwmTransfer *op,LmxWwmSocket fd,uint32_t limit,size_t maximum) {
    const size_t cap=LMX_WWM_HEADER+maximum+1;
    size_t used=0, room=0;
    char *text=NULL;
    while (used<cap && lmx_wwm_wait(fd,0,op->connected,limit,&op->released)) {
        if (used==room) {
            room=room ? room*2 : 4096;
            if (room>cap) room=cap;
            char *next=realloc(text,room);
            if (!next) break;
            text=next;
        }
        int n=(int)recv(fd,text+used,(int)(room-used),0);
        if (n<0 && lmx_wwm_again()) continue;
        if (n<0 || memchr(text+used,0,n)) break;
        if (!n) {
            text[used]=0;
            if (lmx_wwm_body(text,used,maximum)) return text;
            break;
        }
        used+=n;
    }
    free(text);
    return NULL;
}

/* Both the background relay and the Winsock client use this HTTP subset.
   Host remains the configured name even when a numeric address is preferred.
   The send and the entire response share one deadline starting at connect. */
static char *lmx_wwm_http(LmxWwmTransfer *op,const char *host,int ipv6,int port,
                          const char *token,const char *frame,uint32_t limit,size_t maximum) {
    char header[1024], *answer=NULL;
    int n=snprintf(header,sizeof header,
        "POST /wwm HTTP/1.1\r\nHost: %s%s%s:%d\r\nAuthorization: Bearer %s\r\n"
        "Content-Type: application/lmx\r\nContent-Length: %u\r\nConnection: close\r\n\r\n",
        ipv6?"[":"",host,ipv6?"]":"",port,token,(unsigned)strlen(frame));
    if (n<0 || (size_t)n>=sizeof header) return NULL;
#ifdef _WIN32
    WSADATA data;
    if (WSAStartup(MAKEWORD(2,2),&data)) return NULL;
#endif
    LmxWwmSocket fd=lmx_wwm_connect(host,port,op->start,&op->released);
    if (fd!=LMX_WWM_INVALID) {
        op->connected=lmx_wwm_ms();
        lmx_wwm_set(&op->sending,1);
        if (lmx_wwm_write(op,fd,header,limit) && lmx_wwm_write(op,fd,frame,limit))
            answer=lmx_wwm_read(op,fd,limit,maximum);
        lmx_wwm_close(fd);
    }
#ifdef _WIN32
    WSACleanup();
#endif
    return answer;
}
#endif
