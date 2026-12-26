/* Run only in the new private directory made by check_files.sh. */
#include "port_share.h"
#include <sodium/core.h>
#include <assert.h>
#ifdef NDEBUG
#error Assertions are required
#endif
static char home[NCS_PATH+1];
static cJSON *request(const char *path) {
    cJSON *q=cJSON_CreateObject();
    assert(q && cJSON_AddStringToObject(q,"path",path));
    return q;
}
static cJSON *ask(int actor,const char *op,cJSON *q,int expect) {
    cJSON *r=nc_share_files(home,actor,op,q);
    char *text=cJSON_PrintUnformatted(r);
    assert(text && strlen(text)<65536);
    if (cJSON_IsTrue(cJSON_GetObjectItem(r,"ok"))!=expect) {
        fprintf(stderr,"Unexpected reply to %s %s: %.100s\n",op,ncs_string(q,"path"),text);
        abort();
    }
    if (!expect) assert(ncs_string(r,"error"));
    cJSON_free(text);
    cJSON_Delete(q);
    return r;
}
static void simple(const char *op,const char *path,int expect) {
    cJSON_Delete(ask(1,op,request(path),expect));
}
static cJSON *block(int actor,const char *transfer,long long offset,const char *hex,
                    int end,const char *version,int expect) {
    cJSON *q=request("copy.bin");
    cJSON_AddStringToObject(q,"transfer",transfer);
    cJSON_AddStringToObject(q,"hex",hex);
    cJSON_AddNumberToObject(q,"offset",(double)offset);
    cJSON_AddBoolToObject(q,"final",end);
    if (version) cJSON_AddStringToObject(q,"version",version);
    cJSON *r=ask(actor,"fsWrite",q,expect);
    if (expect) {
        assert(cJSON_IsTrue(cJSON_GetObjectItem(r,"done"))==end);
        assert(cJSON_GetNumberValue(cJSON_GetObjectItem(r,"next"))==offset+strlen(hex)/2);
    }
    return r;
}
static cJSON *fetch(const char *path,long long offset,const char *version,int expect) {
    cJSON *q=request(path);
    cJSON_AddNumberToObject(q,"offset",(double)offset);
    if (version) cJSON_AddStringToObject(q,"version",version);
    return ask(1,"fsRead",q,expect);
}
static void move_entry(const char *from,const char *to,int expect) {
    cJSON *q=request(from);
    cJSON_AddStringToObject(q,"to",to);
    cJSON_Delete(ask(1,"fsRename",q,expect));
}
static void check_paths(void) {
    const char *bad[]={"..","a/../b","a//b","a/","/a","c:\\a","a:b","a. ",
                       "a.","AUX.txt","com2.txt","a\nb",".lmx-part-abc","foo/*","\xc0\xaf"};
    for (size_t i=0;i<sizeof bad/sizeof bad[0];++i) simple("fsMkdir",bad[i],0);
    cJSON_Delete(ask(0,"fsList",request(""),0));
    simple("fsDelete","",0);
    simple("fsMkdir","a",1);
    simple("fsMkdir","a/漢字",1);
    simple("fsDelete","a",0);
    move_entry("a/漢字","b",1);
    move_entry("b","a",0);
    move_entry("b","../outside",0);
    simple("fsDelete","a",1);
    simple("fsDelete","b",1);
    puts("PASS names, parent confinement, no overwrite and empty directory removal");
}
static void check_transfer(void) {
    char data[2*NCS_CHUNK+1];
    unsigned char raw[NCS_CHUNK];
    for (int i=0;i<NCS_CHUNK;++i) raw[i]=(unsigned char)i;
    sodium_bin2hex(data,sizeof data,raw,sizeof raw);
    const char *path="copy.bin";
    cJSON_Delete(block(1,"t1",0,"0",1,NULL,0));
    cJSON_Delete(block(1,"t1",0,"xy",1,NULL,0));
    cJSON_Delete(block(1,"t1",0,data,0,NULL,1));
    cJSON_Delete(block(1,"t1",0,data,0,NULL,1));
    cJSON_Delete(block(1,"t1",0,"00",0,NULL,0));
    cJSON_Delete(block(1,"t1",3,"00",1,NULL,0));
    cJSON_Delete(block(2,"t1",NCS_CHUNK,"00",1,NULL,0));
    cJSON_Delete(fetch(path,0,NULL,0));
    cJSON *r=ask(1,"fsList",request(""),1);
    assert(!cJSON_GetArraySize(cJSON_GetObjectItem(r,"entries")));
    cJSON_Delete(r);
    cJSON *saved=block(1,"t1",NCS_CHUNK,"00ff",1,NULL,1);
    cJSON *again=block(1,"t1",NCS_CHUNK,"00ff",1,NULL,1);
    const char *v=ncs_string(saved,"version");
    assert(v && !strcmp(v,ncs_string(again,"version")));
    cJSON_Delete(again);
    cJSON_Delete(block(2,"t1",0,"00",1,NULL,0));
    r=fetch(path,0,v,1);
    assert(!strcmp(ncs_string(r,"hex"),data) && !strcmp(ncs_string(r,"version"),v));
    assert(!cJSON_IsTrue(cJSON_GetObjectItem(r,"eof")));
    cJSON_Delete(r);
    r=fetch(path,NCS_CHUNK,v,1);
    assert(!strcmp(ncs_string(r,"hex"),"00ff") && cJSON_IsTrue(cJSON_GetObjectItem(r,"eof")));
    cJSON_Delete(r);
    cJSON_Delete(block(1,"edit",0,"aa",0,v,1));
    cJSON_Delete(block(2,"race",0,"bb",1,v,1));
    cJSON_Delete(block(1,"edit",1,"cc",1,v,0));
    cJSON_Delete(fetch(path,0,v,0));
    cJSON *q=request(path);
    cJSON_AddStringToObject(q,"version",v);
    cJSON_Delete(ask(1,"fsDelete",q,0));
    r=fetch(path,0,NULL,1);
    assert(!strcmp(ncs_string(r,"hex"),"bb"));
    cJSON_Delete(r);
    cJSON_Delete(saved);
    simple("fsDelete",path,1);
    cJSON_Delete(block(1,"empty",0,"",1,NULL,1));
    r=fetch(path,0,NULL,1);
    assert(!*ncs_string(r,"hex"));
    cJSON_Delete(r);
    simple("fsDelete",path,1);
    puts("PASS binary blocks, hidden staging, duplicate and final retry, actor isolation and stale versions");
}
static void check_pages(void) {
    char path[32];
    for (int i=0;i<70;++i) {
        snprintf(path,sizeof path,"dir%02d",i);
        simple("fsMkdir",path,1);
    }
    int seen[70]={0};
    int offset=0,count=0;
    do {
        cJSON *q=request("");
        cJSON_AddNumberToObject(q,"offset",offset);
        cJSON *r=ask(1,"fsList",q,1);
        cJSON *rows=cJSON_GetObjectItem(r,"entries");
        assert(cJSON_GetArraySize(rows)<=NCS_PAGE);
        for (cJSON *p=rows->child;p;p=p->next) {
            const char *name=ncs_string(p,"name");
            assert(!strncmp(name,"dir",3) && cJSON_IsTrue(cJSON_GetObjectItem(p,"dir")));
            int n=atoi(name+3);
            assert(n>=0 && n<70 && !seen[n]++);
            ++count;
        }
        offset=cJSON_GetObjectItem(r,"next")->valueint;
        cJSON_Delete(r);
        assert(offset==-1 || offset==count);
    } while (offset>=0);
    assert(count==70);
    for (int i=0;i<70;++i) {
        snprintf(path,sizeof path,"dir%02d",i);
        simple("fsDelete",path,1);
    }
    puts("PASS paged listing");
}
#ifndef _WIN32
static void check_links(void) {
    int fd=open("large",O_CREAT|O_EXCL|O_RDWR,0600);
    long long offset=4294967297LL;
    assert(fd>=0 && pwrite(fd,"x",1,offset)==1 && !close(fd));
    cJSON *r=fetch("large",offset,NULL,1);
    assert(!strcmp(ncs_string(r,"hex"),"78"));
    cJSON_Delete(r);
    assert(!symlink("large","alias") && !symlink("..","parent") &&
           !link("large","hard") && !mkfifo("fifo",0600));
    cJSON_Delete(fetch("large",0,NULL,0));
    cJSON_Delete(fetch("alias",0,NULL,0));
    cJSON_Delete(fetch("hard",0,NULL,0));
    cJSON_Delete(fetch("fifo",0,NULL,0));
    simple("fsMkdir","parent/test",0);
    simple("fsList","parent",0);
    simple("fsDelete","hard",0);
    move_entry("alias","renamed",0);
    r=ask(1,"fsList",request(""),1);
    assert(!cJSON_GetArraySize(cJSON_GetObjectItem(r,"entries")));
    cJSON_Delete(r);
    assert(!unlink("alias") && !unlink("hard") && !unlink("parent") && !unlink("fifo") && !unlink("large"));
    puts("PASS large offset, symlinks, hard links and special files");
}
#endif
int main(void) {
    assert(sodium_init()>=0);
#ifdef _WIN32
    WCHAR path[MAX_PATH];
    assert(GetCurrentDirectoryW(MAX_PATH,path) && WideCharToMultiByte(CP_UTF8,0,path,-1,home,sizeof home,NULL,NULL));
#else
    assert(getcwd(home,sizeof home));
#endif
    check_paths();
    check_transfer();
    check_pages();
#ifndef _WIN32
    check_links();
#endif
    return 0;
}
