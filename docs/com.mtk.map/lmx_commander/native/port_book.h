#ifndef NC_BOOK_H
#define NC_BOOK_H
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

/* A book owns a read-only snapshot and a visual line index. Offsets refer to
   the original bytes, including after a resize. Larger documents use F3. */
typedef struct { int size, count, width, *start; char bytes[]; } NcBook;
static void nc_book_free(void *handle) {
    NcBook *b=handle;
    if(b){ free(b->start);free(b); }
}
static void *nc_book_read(int fd, long long length) {
    if(length<0 || length>4*1024*1024) return NULL;
    NcBook *b=calloc(1,sizeof(*b)+(size_t)length+1);
    if(!b) return NULL;
    b->size=(int)length;
    for(int i=0;i<length;){
        int n=(int)pread(fd,b->bytes+i,(size_t)(length-i),i);
        if(n<=0){free(b);return NULL;}
        i+=n;
    }
    /* Do not turn binary content into terminal control sequences. */
    for(unsigned char *s=(unsigned char *)b->bytes; s<(unsigned char *)b->bytes+length;){
        unsigned c=*s++;
        if(c=='\t'){s[-1]=' ';continue;}
        if((c<32 && c!='\r' && c!='\n') || c==127 || (c>=128 && (c<194 || c>244))) goto bad;
        if(c<128)continue;
        if((c==224 && *s<160)||(c==237 && *s>=160)||(c==240 && *s<144)||(c==244 && *s>=144))goto bad;
        for(int j=1+(c>=224)+(c>=240);j>0;j--) if((*s++&192)!=128)goto bad;
    }
    b->start=malloc(sizeof(int)*((size_t)length+2));
    if(b->start)return b;
bad:
    free(b);return NULL;
}
static int nc_book_layout(void *handle,int width,int *focus) {
    NcBook *b=handle;
    if(!b || width<1)return 0;
    if(width==b->width)return b->count;
    int prev=*focus>=0 && *focus<b->count?b->start[*focus]:0;
    b->width=width;b->count=0;
    int i=0;
    if(!strncmp(b->bytes,"\xef\xbb\xbf",3))i=3;
    do{
        if(i<=prev)*focus=b->count;
        b->start[b->count++]=i;
        for(int k=0;k<width && i<b->size && b->bytes[i]!='\n' && b->bytes[i]!='\r';k++){
            do{i++;}while((b->bytes[i]&192)==128);
        }
        if(b->bytes[i]=='\r') {i++;if(b->bytes[i]=='\n')i++;}
        else if(b->bytes[i]=='\n')i++;
    }while(i<b->size);
    b->start[b->count]=i;
    return b->count;
}
static void nc_book_line(void *handle,int i,char *out) {
    NcBook *b=handle;
    out[0]=0;
    if(!b || i<0 || i>=b->count)return;
    int n=b->start[i+1]-b->start[i];
    const char *s=b->bytes+b->start[i];
    while(n && (s[n-1]=='\r'||s[n-1]=='\n'))n--;
    memcpy(out,s,n);out[n]=0;
}
#endif
