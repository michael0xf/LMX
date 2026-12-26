/* Built by check_files.sh. All test data belongs to a new temporary directory. */
#include "port_share.h"
#include <sodium/core.h>
#include <assert.h>
#ifdef NDEBUG
#error Assertions are required
#endif

static const char first[]=".lmx-part-0123456789abcdef0123456789abcdef";
static const char second[]=".lmx-part-fedcba9876543210fedcba9876543210";
static const unsigned char data[]="1234abcdefgh";
static unsigned char block[NCS_CHUNK];

static void check_reopen(NcsDir *d) {
    NcsTemp t;
    NcsMark m,bad,actual;
    unsigned char bytes[sizeof data];
    assert(!ncs_stage(&t,d,"plain"));
    assert(ncs_stage(&t,d,first) && !strcmp(t.name,first));
    assert(ncs_part(&t,data,4,0) && ncs_temp_sync(&t));
    assert(ncs_temp_mark(&t,&m) && m.size==4);
    ncs_temp_close(&t);
    assert(!ncs_resume(&t,d,second,&m));
    assert(!ncs_resume(&t,d,".lmx-part-../file",&m));
    assert(!ncs_resume(&t,d,".lmx-part-0123456789abcdef0123456789abcdeF",&m));
    bad=m; bad.device++;
    assert(!ncs_resume_tail(&t,d,first,&bad));
    bad=m; bad.inode++;
    assert(!ncs_resume_tail(&t,d,first,&bad));
    bad=m; bad.size++;
    assert(!ncs_resume_tail(&t,d,first,&bad));
    assert(ncs_resume(&t,d,first,&m) && !strcmp(t.name,first));
    assert(!ncs_part(&t,data,1,3) && !ncs_temp_truncate(&t,3));
    assert(!ncs_temp_tail(&t,bytes,1,-1) && !ncs_temp_tail(&t,bytes,1,4));
    assert(ncs_temp_tail(&t,bytes,2,1) && !memcmp(bytes,"23",2));
    assert(ncs_part(&t,data+4,8,4) && ncs_temp_sync(&t));
    assert(ncs_temp_mark(&t,&m) && m.size==12);
    ncs_temp_close(&t);
    assert(ncs_resume(&t,d,first,&m));
    assert(ncs_publish(&t,d,"saved",0));
    assert(!ncs_resume(&t,d,first,&m));
    assert(!ncs_published(d,"../saved",&m,NULL));
    assert(!ncs_published(d,"saved",&bad,NULL));
    assert(ncs_published(d,"saved",&m,&actual));
    assert(ncs_load(d,"saved",&actual,0,bytes,12) && !memcmp(bytes,data,12));
    assert(ncs_stage(&t,d,second) && ncs_part(&t,data,12,0));
    assert(ncs_publish(&t,d,"saved",1));
    assert(!ncs_published(d,"saved",&m,NULL));
    assert(ncs_stat(d,"saved",&actual)==1 && ncs_delete(d,"saved",&actual));
    puts("PASS reopen, read without moving append offset, publish and detect replacement");
}
static void check_tail(NcsDir *d) {
    NcsTemp t;
    NcsMark m,actual;
    unsigned char bytes[4];
    assert(ncs_stage(&t,d,first) && ncs_temp_sync(&t));
    assert(ncs_temp_mark(&t,&m) && !m.size);
    ncs_temp_close(&t);
    assert(ncs_resume(&t,d,first,&m));
    assert(ncs_part(&t,data,4,0) && ncs_temp_sync(&t));
    assert(ncs_temp_mark(&t,&m) && m.size==4);
    assert(ncs_part(&t,data+4,3,4));
    ncs_temp_close(&t);
    assert(!ncs_resume(&t,d,first,&m));
    assert(ncs_resume_tail(&t,d,first,&m));
    assert(ncs_temp_tail(&t,bytes,3,4) && !memcmp(bytes,"abc",3));
    assert(!ncs_temp_truncate(&t,2) && !ncs_temp_truncate(&t,5));
    assert(ncs_temp_truncate(&t,4) && !ncs_temp_truncate(&t,4));
    assert(ncs_temp_tail(&t,bytes,4,0) && !memcmp(bytes,data,4));
    assert(ncs_part(&t,block,sizeof block,4) && ncs_temp_sync(&t));
    ncs_temp_close(&t);
    assert(ncs_resume_tail(&t,d,first,&m));
    assert(ncs_part(&t,data,1,4+NCS_CHUNK));
    assert(!ncs_temp_truncate(&t,4));
    assert(ncs_temp_mark(&t,&actual) && actual.size==5+NCS_CHUNK);
    ncs_temp_close(&t);
    assert(!ncs_resume_tail(&t,d,first,&m));
    assert(ncs_resume(&t,d,first,&actual));
    ncs_drop(&t);
    assert(ncs_stat(d,first,&actual)==0);
    puts("PASS empty stage, exact replay boundary, interrupted write and bounded rollback");
}
static void check_names(NcsDir *d) {
    NcsTemp t;
    NcsMark m,other;
    assert(ncs_stage(&t,d,first) && ncs_temp_mark(&t,&m));
    ncs_temp_close(&t);
    assert(ncs_stage(&t,d,second) && ncs_temp_mark(&t,&other));
    ncs_temp_close(&t);
    assert(!ncs_resume(&t,d,first,&other) && !ncs_resume_tail(&t,d,second,&m));
    assert(!ncs_published(d,first,&m,NULL));
    assert(ncs_resume(&t,d,first,&m));
    ncs_drop(&t);
#ifndef _WIN32
    assert(!symlinkat(second,d->fd,first));
    assert(!ncs_resume(&t,d,first,&other));
    assert(!unlinkat(d->fd,first,0));
    assert(!linkat(d->fd,second,d->fd,first,0));
    assert(!ncs_resume(&t,d,first,&other) && !ncs_resume(&t,d,second,&other));
    assert(!unlinkat(d->fd,first,0));
#endif
    assert(ncs_resume(&t,d,second,&other));
    ncs_drop(&t);
    puts("PASS only the named and identified transfer is eligible for cleanup");
}
/* Lose the process after recording the last block, on either side of rename.
   Reconstruct only the plain journal fields, as a fresh owner would. */
static void check_publish(NcsDir *d,int renamed) {
    NcsUpload *u=ncs_uploads;
    const char *leaf=renamed?"after":"before";
    size_t n=sizeof data-1;
    assert(ncs_begin(u,d,"abc",leaf,"",2));
    assert(ncs_part(&u->file,data,n,0) && ncs_temp_sync(&u->file));
    assert(!crypto_generichash_update(&u->hash,data,n));
    assert(ncs_digest(u,u->r.content) && ncs_temp_mark(&u->file,&u->r.mark));
    u->r.next=(long long)n;
    u->r.blocks=1;
    u->r.state=NCS_PUBLISH;
    assert(ncs_hash(u->r.block,data,n));
    NcsReceipt snapshot=u->r;
    strcpy(snapshot.magic,"MXUP01");
    assert(ncs_sum(snapshot.check,&snapshot) && ncs_valid_record(&snapshot));
    if (renamed) assert(ncs_publish(&u->file,d,leaf,0));
    else ncs_temp_close(&u->file);
    memset(u,0,sizeof *u);
    u->r=snapshot;
    assert(ncs_recover(u,d,leaf,1));
    assert(u->r.state==(renamed?NCS_DONE:NCS_PUBLISH));
    cJSON *ack=renamed?ncs_ack(u):ncs_complete(u,d,leaf);
    assert(ack && cJSON_IsTrue(cJSON_GetObjectItem(ack,"done")));
    cJSON_Delete(ack);
    NcsMark m;
    assert(ncs_stat(d,leaf,&m)==1 && ncs_matches(&m,u->r.version));
    assert(ncs_load(d,leaf,&m,0,block,n) && !memcmp(block,data,n));
    assert(ncs_delete(d,leaf,&m) && ncs_release(u));
}
int main(void) {
    char home[NCS_PATH+1],name[48]="resume-";
    unsigned char salt[16];
    NcsDir d;
    NcsMark dir;
    assert(sodium_init()>=0);
    randombytes_buf(salt,sizeof salt);
    sodium_bin2hex(name+7,sizeof name-7,salt,sizeof salt);
#ifdef _WIN32
    WCHAR path[MAX_PATH];
    DWORD n=GetCurrentDirectoryW(MAX_PATH,path);
    assert(n && n<MAX_PATH && WideCharToMultiByte(CP_UTF8,0,path,-1,home,sizeof home,NULL,NULL));
#else
    assert(getcwd(home,sizeof home));
#endif
    assert(ncs_root(&d,home) && ncs_mkdir(&d,name) && ncs_enter(&d,name));
    check_reopen(&d);
    check_tail(&d);
    check_names(&d);
    check_publish(&d,0);
    check_publish(&d,1);
    puts("PASS restart immediately before and after final publication");
    ncs_close(&d);
    assert(ncs_root(&d,home) && ncs_stat(&d,name,&dir)==1 && dir.directory);
    assert(ncs_delete(&d,name,&dir));
    ncs_close(&d);
    return 0;
}
