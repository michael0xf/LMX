#include <curl/curl.h>
#include <string.h>
#include "kurl.h"

extern CURLcode wt_configure(CURL *curl);
extern void wt_set_ca(char *pem,unsigned size);
static unsigned char *output;
static size_t length, capacity;
static size_t receive(char *p, size_t n, size_t size, void *unused) {
    size_t count=n*size;
    if(count>capacity-length)return 0;
    memcpy(output+length,p,count);
    length+=count;
    return count;
}

int wt_read(const char *url,char *pem,unsigned pem_size,unsigned char *out,unsigned cap,int klib) {
    wt_set_ca(pem,pem_size);
    output=out;
    capacity=cap;
    length=0;
    if(curl_global_init(CURL_GLOBAL_DEFAULT)!=CURLE_OK)return -1;
    if(klib) {
        kurl_t *stream=kurl_open(url,NULL);
        if(!stream)return -2;
        ssize_t n=kurl_read(stream,out,cap);
        if(kurl_error(stream))n=-1;
        kurl_close(stream);
        return n;
    }
    CURL *handle=curl_easy_init();
    if(!handle)return -3;
    CURLcode result=wt_configure(handle);
    if(!result)result=curl_easy_setopt(handle,CURLOPT_URL,url);
    if(!result)result=curl_easy_setopt(handle,CURLOPT_WRITEFUNCTION,receive);
    if(!result)result=curl_easy_perform(handle);
    curl_easy_cleanup(handle);
    return result ? -(int)result : (int)length;
}
