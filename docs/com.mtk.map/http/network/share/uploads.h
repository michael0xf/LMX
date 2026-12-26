#ifndef NC_SHARE_UPLOADS_H
#define NC_SHARE_UPLOADS_H
#include "port_receipts.h"

/* Transfer section of the owner's journal. This has a different lifetime
 * from Mix document history: each slot replaces only its own last receipt.
 * Do not serialise handles, pointers or a libsodium state. */
enum { NCS_OPEN=1, NCS_PUBLISH=2, NCS_DONE=3 };
typedef struct {
    char check[33],magic[8],root[33],owner[33],peer[33];
    char path[NCS_PATH+1],temp[48],base[33],id[33],block[33],version[33];
    unsigned char content[32];
    NcsMark mark;
    uint64_t age,blocks;
    long long last,next;
    int actor,state;
} NcsReceipt;
typedef struct {
    NcsReceipt r;
    NcsTemp file;
    int held;
    crypto_generichash_state hash;
} NcsUpload;
static NcsUpload ncs_uploads[NCS_RECENT];
static uint64_t ncs_clock;
static char ncs_registry[165],ncs_export[33];
static int ncs_failed,ncs_registered;

static int ncs_sum(char out[33],const NcsReceipt *r) {
    return ncs_hash(out,(const char *)r+sizeof r->check,sizeof *r-sizeof r->check);
}
static int ncs_store(NcsUpload *u) {
    if (!ncr_ready) return 1; /* isolated file port */
    NcsReceipt *r=&u->r;
    strcpy(r->magic,"MXUP01");
    if (ncs_failed || !ncs_sum(r->check,r) || !ncr_put((int)(u-ncs_uploads),r,sizeof *r)) {
        ncs_failed=1; /* never ACK a block that cannot be recovered */
        return 0;
    }
    return 1;
}
static int ncs_digest(NcsUpload *u,unsigned char out[32]) {
    crypto_generichash_state copy=u->hash;
    return crypto_generichash_final(&copy,out,32)==0;
}
static int ncs_release(NcsUpload *u) {
    if (u->held) ncs_drop(&u->file);
    int save=u->r.age!=0;
    memset(u,0,sizeof *u);
    return !save || ncs_store(u);
}
static void ncs_finish(void) {
    for (int i=0;i<NCS_RECENT;++i) {
        NcsUpload *u=ncs_uploads+i;
        if (u->held) {
            if (ncr_ready) ncs_temp_close(&u->file);
            else ncs_drop(&u->file);
            u->held=0;
        }
    }
    ncr_close();
}
static int ncs_cleanup(void) {
    if (!ncs_registered && atexit(ncs_finish)) return 0;
    ncs_registered=1;
    return 1;
}
static NcsUpload *ncs_upload(const char *id,NcsUpload **old) {
    *old=ncs_uploads;
    for (int i=0;i<NCS_RECENT;++i) {
        NcsUpload *u=ncs_uploads+i;
        if (u->r.age && !strcmp(id,u->r.id)) return u;
        if (u->r.age<(*old)->r.age) *old=u;
    }
    return NULL;
}
static int ncs_begin(NcsUpload *u,NcsDir *d,const char *id,const char *path,
                     const char *version,int actor) {
    unsigned char token[16];
    if (!ncs_cleanup() || !ncs_release(u)) return 0;
    NcsReceipt *r=&u->r;
    randombytes_buf(token,sizeof token);
    strcpy(r->temp,".lmx-part-");
    sodium_bin2hex(r->temp+10,sizeof r->temp-10,token,sizeof token);
    if (crypto_generichash_init(&u->hash,NULL,0,32) || !ncs_stage(&u->file,d,r->temp)) return 0;
    u->held=1;
    strcpy(r->id,id);
    strcpy(r->root,ncs_export);
    strcpy(r->owner,ncs_registry);
    strcpy(r->peer,ncs_registry+(actor-1)*33);
    strcpy(r->path,path);
    strcpy(r->base,version);
    r->actor=actor;
    r->age=++ncs_clock;
    r->state=NCS_OPEN;
    if (!ncs_temp_mark(&u->file,&r->mark) || !ncs_digest(u,r->content) || !ncs_store(u)) {
        ncs_release(u);
        return 0;
    }
    return 1;
}
static int ncs_check_content(NcsUpload *u,NcsDir *d,const char *leaf,const NcsMark *final) {
    unsigned char block[NCS_CHUNK],hash[32];
    if (crypto_generichash_init(&u->hash,NULL,0,32)) return 0;
    for (long long pos=0;pos<u->r.next;) {
        size_t n=u->r.next-pos>NCS_CHUNK?NCS_CHUNK:(size_t)(u->r.next-pos);
        if (!(final?ncs_load(d,leaf,final,pos,block,n):ncs_temp_tail(&u->file,block,n,pos)) ||
            crypto_generichash_update(&u->hash,block,n)) return 0;
        pos+=(long long)n;
    }
    return ncs_digest(u,hash) && !memcmp(hash,u->r.content,sizeof hash);
}
static int ncs_recorded(NcsUpload *u,const NcsMark *mark) {
    if (!ncs_version(u->r.version,mark)) return 0;
    u->r.state=NCS_DONE;
    return ncs_store(u);
}
static int ncs_recover(NcsUpload *u,NcsDir *d,const char *leaf,int same_guest) {
    NcsReceipt *r=&u->r;
    if (r->state==NCS_DONE) return same_guest || ncs_release(u);
    if (!ncs_resume_tail(&u->file,d,r->temp,&r->mark)) {
        /* A crash after the rename can precede writing its receipt. */
        NcsMark actual;
        if (same_guest && r->state==NCS_PUBLISH && ncs_published(d,leaf,&r->mark,&actual) &&
            ncs_check_content(u,d,leaf,&actual)) return ncs_recorded(u,&actual);
        /* Missing, replaced or unrelated file. Leave it untouched. */
        return ncs_release(u);
    }
    u->held=1;
    if (!ncs_check_content(u,d,leaf,NULL)) {
        ncs_temp_close(&u->file);
        u->held=0;
        return ncs_release(u);
    }
    if (!same_guest || !r->blocks || ncs_target(d,leaf,r->base)) return ncs_release(u);
    NcsMark m;
    if (!ncs_temp_mark(&u->file,&m)) return 0;
    /* Only the unacknowledged tail of one interrupted write may be cut. */
    if (m.size>r->mark.size && !ncs_temp_truncate(&u->file,r->next)) return 0;
    return m.size>=r->mark.size;
}
static int ncs_valid_record(const NcsReceipt *r) {
    char sum[33];
    if (memcmp(r->magic,"MXUP01",7) || !ncs_sum(sum,r) || memcmp(sum,r->check,33)) return 0;
    if (!r->age) return 1;
    return r->age<UINT64_MAX && r->state>=NCS_OPEN && r->state<=NCS_DONE &&
        r->actor>0 && r->actor<=5 && !r->root[32] && !r->owner[32] && !r->peer[32] &&
        !r->path[NCS_PATH] && !r->temp[47] && ncs_temp_name(r->temp) && !r->base[32] &&
        !r->id[32] && !r->block[32] && !r->version[32] && r->last>=0 &&
        r->next>=r->last && r->next<=NCS_MAX && r->next-r->last<=NCS_CHUNK &&
        (uint64_t)r->next==r->mark.size && !r->mark.directory;
}
static int ncs_journal_start(const char *root,const char *parent,const char *pins) {
    if (!root || !*root || !pins) return 1;
    if (!parent || !ncs_hash(ncs_export,root,strlen(root)) ||
        !ncs_cleanup() || !ncr_open(parent,root)) return 0;
    memcpy(ncs_registry,pins,sizeof ncs_registry);
    /* Validate all receipts before performing any cleanup in the export. */
    for (int i=0;i<NCS_RECENT;i++) {
        NcsReceipt *r=&ncs_uploads[i].r;
        int present=ncr_get(i,r,sizeof *r);
        if (present<0 || (present && !ncs_valid_record(r))) return 0;
    }
    for (int i=0;i<NCS_RECENT;i++) {
        NcsUpload *u=&ncs_uploads[i];
        NcsReceipt *r=&u->r;
        if (!r->age) continue;
        if (strcmp(r->root,ncs_export) || strcmp(r->owner,ncs_registry)) {
            memset(u,0,sizeof *u);
            continue;
        }
        if (r->age>ncs_clock) ncs_clock=r->age;
        int guest=!strcmp(r->peer,ncs_registry+33*(r->actor-1));
        char leaf[256];
        NcsDir dir;
        if (!ncs_resolve(&dir,root,r->path,0,leaf)) {
            memset(u,0,sizeof *u);
            continue;
        }
        int ok=ncs_recover(u,&dir,leaf,guest);
        ncs_close(&dir);
        if (!ok) return 0;
    }
    return 1;
}
static cJSON *ncs_ack(NcsUpload *u) {
    NcsReceipt *v=&u->r;
    cJSON *r=ncs_reply(NULL);
    if (!r || !cJSON_AddNumberToObject(r,"next",(double)v->next) ||
        !cJSON_AddBoolToObject(r,"done",v->state==NCS_DONE) ||
        (v->state==NCS_DONE && !cJSON_AddStringToObject(r,"version",v->version))) {
        cJSON_Delete(r);
        return NULL;
    }
    return r;
}
static cJSON *ncs_complete(NcsUpload *u,NcsDir *d,const char *leaf) {
    const char *err=ncs_target(d,leaf,u->r.base);
    if (err) { ncs_release(u); return ncs_reply(err); }
    if (!u->held || !ncs_publish(&u->file,d,leaf,*u->r.base!=0)) return ncs_reply("Cannot publish file");
    u->held=0;
    NcsMark m;
    if (!ncs_published(d,leaf,&u->r.mark,&m) || !ncs_recorded(u,&m))
        return ncs_reply("Check destination");
    return ncs_ack(u);
}
#endif
