#ifndef NC_PORT_MACHINE_TERM_H
#define NC_PORT_MACHINE_TERM_H
#include <stdint.h>
#include <string.h>
#include <cJSON.h>
#include <vterm.h>
#ifdef NC_GUI
#include "port_frame.h"
#define nc_rt_row(vt,row,y,x,w) (nc_vt_row((vt),(row),(y),(x),(w)),1)
#else
#define nc_rt_row(vt,row,y,x,w) 0
#endif

/* PTY offsets are byte counts. Keep them exact even after 2 GiB. */
static int nc_rt_number(cJSON *msg,const char *name,uint64_t *dst) {
    cJSON *node=cJSON_GetObjectItemCaseSensitive(msg,name);
    if (!cJSON_IsNumber(node)) return 0;
    double n=cJSON_GetNumberValue(node);
    if (!(n>=0 && n<=9007199254740991.0)) return 0;
    *dst=(uint64_t)n;
    return (double)*dst==n;
}
static int nc_rt_input(cJSON *msg,const char *bytes,int n) {
    static const char hex[]="0123456789abcdef";
    char text[8193];
    if (!msg || !bytes || n<0 || n>4096) return 0;
    for (int i=0; i<n; ++i) {
        unsigned c=(unsigned char)bytes[i];
        text[2*i]=hex[c>>4];
        text[2*i+1]=hex[c&15];
    }
    text[2*n]=0;
    return cJSON_AddStringToObject(msg,"data",text)!=NULL;
}
static int nc_rt_output(cJSON *msg,char *bytes) {
    const char *s=cJSON_GetStringValue(cJSON_GetObjectItemCaseSensitive(msg,"data"));
    if (!s || !bytes) return -1;
    size_t n=strlen(s);
    if (n>16384 || n%2) return -1;
    unsigned a=0;
    for (size_t i=0;i<n;++i) {
        unsigned c=(unsigned char)s[i];
        if (c>='0' && c<='9') c-='0';
        else if (c>='a' && c<='f') c=c-'a'+10;
        else return -1;
        if (i%2) bytes[i/2]=(char)(16*a+c);
        else a=c;
    }
    return (int)(n/2);
}
#endif
