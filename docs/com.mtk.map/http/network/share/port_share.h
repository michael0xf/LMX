#ifndef NC_SHARE_FILES_H
#define NC_SHARE_FILES_H

/* File service of one serial WWM owner. The caller has authenticated the
 * actor, selected a private export and authorised this operation. There
 * is no user-controlled host path or process invocation in this port. */
#ifdef _WIN32
#include <windows.h>
#endif
#include <cJSON.h>
#include <sodium/crypto_generichash.h>
#include <sodium/randombytes.h>
#include <sodium/utils.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#include <stdio.h>

enum { NCS_PATH=4095, NCS_CHUNK=16384, NCS_PAGE=32, NCS_RECENT=32 };
#define NCS_MAX 9007199254740991LL

typedef struct {
    uint64_t device, inode, size, mtime, subsec, change, extra, directory;
} NcsMark;

static int ncs_hash(char out[33], const void *bytes, size_t n) {
    unsigned char id[16];
    if (crypto_generichash(id,sizeof id,bytes,n,NULL,0)) return 0;
    sodium_bin2hex(out,33,id,sizeof id);
    return 1;
}
static int ncs_version(char out[33], const NcsMark *m) {
    return ncs_hash(out,m,sizeof *m);
}
static int ncs_same(const NcsMark *a,const NcsMark *b) {
    return a->device==b->device && a->inode==b->inode;
}
static int ncs_utf8(const unsigned char *p) {
    while (*p) {
        unsigned b=*p++;
        if (b<32 || b==127) return 0;
        if (b<128) continue;
        if (b<194 || b>244 || (b==224 && *p<160) || (b==237 && *p>=160) ||
            (b==240 && *p<144) || (b==244 && *p>=144)) return 0;
        int n=b<224?1:b<240?2:3;
        while (n--) if ((*p++&192)!=128) return 0;
    }
    return 1;
}
static int ncs_name(const char *name) {
    size_t n=strlen(name);
    if (!n || n>255 || name[n-1]=='.' || name[n-1]==' ' ||
        strpbrk(name,"/\\:\"<>?*|") || !ncs_utf8((const unsigned char *)name)) return 0;
    char upper[256];
    for (size_t i=0;i<=n;++i) {
        char c=name[i];
        upper[i]=c>='a' && c<='z'?c-32:c;
    }
    if (!strncmp(upper,".LMX-PART-",10)) return 0;
    n=strcspn(upper,".");
    while (n && upper[n-1]==' ') --n;
    upper[n]=0;
    if (!strcmp(upper,"CON") || !strcmp(upper,"PRN") || !strcmp(upper,"AUX") ||
        !strcmp(upper,"NUL") || !strcmp(upper,"CONIN$") || !strcmp(upper,"CONOUT$")) return 0;
    if (!strncmp(upper,"COM",3) || !strncmp(upper,"LPT",3)) {
        if (n==4 && upper[3]>='0' && upper[3]<='9') return 0;
        if (n==5 && (unsigned char)upper[3]==194 && strchr("\xb9\xb2\xb3",upper[4])) return 0;
    }
    return 1;
}
static const char *ncs_string(cJSON *args,const char *key) {
    return cJSON_GetStringValue(cJSON_GetObjectItemCaseSensitive(args,key));
}
static long long ncs_offset(cJSON *args,int optional) {
    cJSON *node=cJSON_GetObjectItemCaseSensitive(args,"offset");
    if (!node && optional) return 0;
    if (!cJSON_IsNumber(node)) return -1;
    double n=cJSON_GetNumberValue(node);
    if (!(n>=0 && n<=NCS_MAX) || (double)(long long)n!=n) return -1;
    return (long long)n;
}
static cJSON *ncs_reply(const char *error) {
    cJSON *r=cJSON_CreateObject();
    if (!r || !cJSON_AddBoolToObject(r,"ok",!error) ||
        (error && !cJSON_AddStringToObject(r,"error",error))) {
        cJSON_Delete(r);
        return NULL;
    }
    return r;
}
typedef struct {
    cJSON *entries;
    long long skip;
    int count;
} NcsList;

static int ncs_entry(NcsList *page,const char *name,const NcsMark *m) {
    if (page->skip) { --page->skip; return 1; }
    if (page->count==NCS_PAGE) { ++page->count; return 0; }
    char version[33];
    cJSON *item=cJSON_CreateObject();
    if (!item || !ncs_version(version,m) || !cJSON_AddStringToObject(item,"name",name) ||
        !cJSON_AddBoolToObject(item,"dir",m->directory!=0) ||
        !cJSON_AddNumberToObject(item,"size",m->directory?0:(double)m->size) ||
        !cJSON_AddStringToObject(item,"version",version) ||
        !cJSON_AddItemToArray(page->entries,item)) {
        cJSON_Delete(item);
        return -1;
    }
    ++page->count;
    return 1;
}
#ifdef _WIN32
#include "share_win.h"
#else
#include "share_posix.h"
#endif

/* Resolve each component against the preceding open directory. Never
 * normalise "..", repeat a separator, or expose a staging filename. */
static int ncs_resolve(NcsDir *d,const char *root,const char *path,int list,char leaf[256]) {
    if (!path || strlen(path)>NCS_PATH || (!list && !*path) || !ncs_root(d,root)) return 0;
    while (*path) {
        const char *end=strchr(path,'/');
        size_t n=end?(size_t)(end-path):strlen(path);
        if (n>255 || (end && !end[1])) break;
        memcpy(leaf,path,n);
        leaf[n]=0;
        if (!ncs_name(leaf)) break;
        if (!list && !end) return 1;
        if (!ncs_enter(d,leaf)) break;
        path+=n+(end!=NULL);
    }
    if (!*path && list) return 1;
    ncs_close(d);
    return 0;
}
static cJSON *ncs_list(NcsDir *dir,cJSON *args) {
    long long offset=ncs_offset(args,1);
    if (offset<0) return ncs_reply("Invalid offset");
    cJSON *r=ncs_reply(NULL);
    if (!r) return NULL;
    NcsList page={cJSON_AddArrayToObject(r,"entries"),offset,0};
    if (page.entries && ncs_scan(dir,&page) &&
        cJSON_AddNumberToObject(r,"next",page.count>NCS_PAGE?(double)offset+NCS_PAGE:-1))
        return r;
    cJSON_Delete(r);
    return ncs_reply("Cannot list directory");
}
static int ncs_matches(const NcsMark *m,const char *version) {
    char current[33];
    return !*version || (ncs_version(current,m) && !strcmp(current,version));
}
static cJSON *ncs_read(NcsDir *dir,const char *leaf,cJSON *args,const char *version) {
    long long offset=ncs_offset(args,0);
    NcsMark m;
    int status=ncs_stat(dir,leaf,&m);
    if (!status) return ncs_reply("Not found");
    if (status<0 || m.directory) return ncs_reply("Not a shared file");
    if (!ncs_matches(&m,version)) return ncs_reply("File changed");
    if (offset<0 || (uint64_t)offset>m.size) return ncs_reply("Invalid offset");
    size_t n=m.size-offset>NCS_CHUNK?NCS_CHUNK:(size_t)(m.size-offset);
    unsigned char *bytes=malloc(n+1);
    char *hex=malloc(2*n+1),stamp[33];
    if (!bytes || !hex || !ncs_version(stamp,&m)) { free(bytes); free(hex); return NULL; }
    if (!ncs_load(dir,leaf,&m,offset,bytes,n)) {
        free(bytes); free(hex); return ncs_reply("File changed");
    }
    sodium_bin2hex(hex,2*n+1,bytes,n);
    free(bytes);
    cJSON *r=ncs_reply(NULL);
    if (!r || !cJSON_AddStringToObject(r,"hex",hex) ||
        !cJSON_AddNumberToObject(r,"next",(double)(offset+n)) ||
        !cJSON_AddNumberToObject(r,"size",(double)m.size) ||
        !cJSON_AddStringToObject(r,"version",stamp) ||
        !cJSON_AddBoolToObject(r,"eof",offset+n==m.size)) {
        cJSON_Delete(r);
        r=NULL;
    }
    free(hex);
    return r;
}

/* One in-flight block per transfer, acknowledged in order. A lost
 * response (even to the final block) can be recovered without a second
 * write. Only handles owned by this process can ever be resumed. */
typedef struct {
    char id[33],block[33],version[33];
    long long last,next;
    uint64_t age;
    int done;
    NcsTemp file;
} NcsUpload;
static NcsUpload ncs_uploads[NCS_RECENT];
static uint64_t ncs_clock;
static void ncs_release(NcsUpload *u) {
    if (u->age && !u->done) ncs_drop(&u->file);
    memset(u,0,sizeof *u);
}
static void ncs_finish(void) {
    for (int i=0;i<NCS_RECENT;++i) ncs_release(&ncs_uploads[i]);
}
static NcsUpload *ncs_upload(const char *id,NcsUpload **old) {
    *old=ncs_uploads;
    for (int i=0;i<NCS_RECENT;++i) {
        NcsUpload *u=ncs_uploads+i;
        if (u->age && !strcmp(id,u->id)) return u;
        if (u->age<(*old)->age) *old=u;
    }
    return NULL;
}
static cJSON *ncs_ack(NcsUpload *u) {
    cJSON *r=ncs_reply(NULL);
    if (!r || !cJSON_AddNumberToObject(r,"next",(double)u->next) ||
        !cJSON_AddBoolToObject(r,"done",u->done) ||
        (u->done && !cJSON_AddStringToObject(r,"version",u->version))) {
        cJSON_Delete(r);
        return NULL;
    }
    return r;
}
static const char *ncs_target(NcsDir *dir,const char *leaf,const char *version) {
    NcsMark m;
    int exists=ncs_stat(dir,leaf,&m);
    if (exists<0 || (exists && m.directory)) return "Not a shared file";
    if (*version) return exists && ncs_matches(&m,version)?NULL:"File changed";
    return exists?"Destination exists":NULL;
}
static cJSON *ncs_write(NcsDir *d,const char *root,const char *leaf,const char *path,
                        int actor,cJSON *args,const char *version) {
    const char *transfer=ncs_string(args,"transfer"),*hex=ncs_string(args,"hex");
    cJSON *end=cJSON_GetObjectItemCaseSensitive(args,"final");
    long long offset=ncs_offset(args,0);
    if (!transfer || !*transfer || strlen(transfer)>64 ||
        strspn(transfer,"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-")!=strlen(transfer) ||
        !hex || strlen(hex)>2*NCS_CHUNK || !cJSON_IsBool(end) || offset<0)
        return ncs_reply("Invalid block");
    int final=cJSON_IsTrue(end);
    size_t n=strlen(hex)/2;
    if (strlen(hex)%2 || (!n && !final) || offset>NCS_MAX-(long long)n)
        return ncs_reply("Invalid block");
    unsigned char *bytes=malloc(n+1);
    char id[33],block[33],key[2*NCS_PATH+128];
    if (!bytes) return NULL;
    int k=snprintf(key,sizeof key,"%d:%s:%s:%s%c%s",actor,transfer,version,root,0,path);
    if (k<=0 || (size_t)k>=sizeof key || !ncs_hash(id,key,(size_t)k) ||
        sodium_hex2bin(bytes,n+1,hex,2*n,NULL,NULL,NULL) || !ncs_hash(block,bytes,n)) {
        free(bytes);
        return ncs_reply("Invalid block");
    }
    NcsUpload *old,*u=ncs_upload(id,&old);
    if (u && u->last==offset && u->done==final && !strcmp(u->block,block)) {
        free(bytes);
        u->age=++ncs_clock;
        return ncs_ack(u);
    }
    if (u?(u->done || u->next!=offset):offset!=0) {
        free(bytes);
        return ncs_reply("Wrong transfer offset");
    }
    if (!u || final) {
        const char *reason=ncs_target(d,leaf,version);
        if (reason) {
            if (u) ncs_release(u);
            free(bytes);
            return ncs_reply(reason);
        }
    }
    if (!u) {
        unsigned char token[16];
        char temp[48]=".lmx-part-";
        randombytes_buf(token,sizeof token);
        sodium_bin2hex(temp+10,sizeof temp-10,token,sizeof token);
        u=old;
        if (!ncs_clock && atexit(ncs_finish)) { free(bytes); return ncs_reply("Cannot stage file"); }
        ncs_release(u);
        if (!ncs_stage(&u->file,d,temp)) { free(bytes); return ncs_reply("Cannot stage file"); }
        strcpy(u->id,id);
    }
    u->age=++ncs_clock;
    int written=ncs_part(&u->file,bytes,n,offset);
    free(bytes);
    if (!written || (final && !ncs_publish(&u->file,d,leaf,*version!=0))) {
        ncs_release(u);
        return ncs_reply("Cannot write file");
    }
    u->last=offset;
    u->next=offset+(long long)n;
    u->done=final;
    strcpy(u->block,block);
    if (final) {
        NcsMark m;
        if (ncs_stat(d,leaf,&m)!=1 || !ncs_version(u->version,&m)) {
            ncs_release(u);
            return ncs_reply("Check destination");
        }
    }
    return ncs_ack(u);
}
static cJSON *ncs_apply(NcsDir *d,const char *root,const char *leaf,const char *path,
                        int actor,const char *op,cJSON *args) {
    const char *version=ncs_string(args,"version");
    if (!cJSON_GetObjectItemCaseSensitive(args,"version")) version="";
    if (!version || (*version && (strlen(version)!=32 || strspn(version,"0123456789abcdef")!=32)))
        return ncs_reply("Invalid version");
    if (!strcmp(op,"fsList")) return ncs_list(d,args);
    if (!strcmp(op,"fsRead")) return ncs_read(d,leaf,args,version);
    if (!strcmp(op,"fsWrite")) return ncs_write(d,root,leaf,path,actor,args,version);
    if (!strcmp(op,"fsMkdir")) return ncs_reply(ncs_mkdir(d,leaf)?NULL:"Cannot create directory");
    NcsMark m;
    int status=ncs_stat(d,leaf,&m);
    if (!status) return ncs_reply("Not found");
    if (status<0) return ncs_reply("Not a shared file");
    if (!ncs_matches(&m,version)) return ncs_reply("File changed");
    if (!strcmp(op,"fsDelete"))
        return ncs_reply(ncs_delete(d,leaf,&m)?NULL:"Cannot remove entry");
    if (!strcmp(op,"fsRename")) {
        NcsDir dst;
        char to[256];
        if (!ncs_resolve(&dst,root,ncs_string(args,"to"),0,to)) return ncs_reply("Invalid destination");
        const char *error=ncs_stat(&dst,to,&m)!=0?"Destination exists":
            ncs_move(d,leaf,&dst,to)?NULL:"Cannot rename entry";
        ncs_close(&dst);
        return ncs_reply(error);
    }
    return ncs_reply("Unknown operation");
}
static cJSON *nc_share_files(const char *root,int actor,const char *op,cJSON *args) {
    if (!root || !*root || actor<=0 || !op || !cJSON_IsObject(args)) return ncs_reply("Access denied");
    const char *path=ncs_string(args,"path");
    NcsDir dir;
    char leaf[256]={0};
    if (!ncs_resolve(&dir,root,path,!strcmp(op,"fsList"),leaf)) return ncs_reply("Invalid shared path");
    cJSON *result=ncs_apply(&dir,root,leaf,path,actor,op,args);
    ncs_close(&dir);
    return result;
}
#endif
