/* cc -std=c99 -Itables -I"$vendor/jsmn" tests/json_lines.c */
#define _GNU_SOURCE
#define _FILE_OFFSET_BITS 64
#include "../port_json_lines.h"
#include <assert.h>

static char path[1024];

static NcSourceView *load(const char *bytes,int size) {
    int fd=open(path,O_WRONLY|O_CREAT|O_TRUNC,0600);
    assert(fd>=0 && write(fd,bytes,(size_t)size)==size && !close(fd));
    NcSourceView *v=nc_sv_open(path);
    if (!v) return NULL;
    int rc;
    do { rc=nc_sv_read(v); } while (!rc);
    if (rc<0) { nc_sv_free(v); return NULL; }
    return v;
}

static void release(NcJl *j,NcSourceView *v,const char *bytes) {
    assert(j->done==j->count && nc_jl_step(j)==1);
    nc_jl_free(j);
    assert(!memcmp(v->data,bytes,(size_t)v->size) && !v->data[v->size]);
    nc_sv_free(v);
}

int main(void) {
    char dir[]="/tmp/lmx-jsonl-XXXXXX";
    assert(mkdtemp(dir) && !chdir(dir) && getcwd(path,sizeof path-16));
    strcat(path,"/records.jsonl");
    const char mixed[]="  {\"ёж\": 7}\r\n{\"я\":\r\n [9007199254740993] \r\r\n"
                       "null false\nfalse\rnull\n\"\\ud83d\\ude00\\n\"\n"
                       "\"\\ud83\"\r\n\t \n -2.00e-12";
    NcSourceView *v=load(mixed,sizeof mixed-1);
    NcJl *j=nc_jl_new(v);
    assert(j && j->count==11 && !nc_jl_tree(j,0));
    assert(nc_jl_step(j)==1 && j->errors==5);
    const int offsets[]={-1,6,-1,0,5,-1,-1,-1,6,2,-1};
    for (int i=0;i<j->count;++i) {
        assert(nc_jl_bad(j,i)==offsets[i]);
        if (offsets[i]>=0) assert(!nc_jl_tree(j,i));
    }
    assert(nc_jl_find(j,0,-1)==-1 && nc_jl_find(j,0,1)==1);
    assert(nc_jl_find(j,1,1)==3 && nc_jl_find(j,3,1)==4);
    assert(nc_jl_find(j,8,-1)==4 && nc_jl_find(j,9,1)==-1);
    assert(nc_jl_find(j,j->count,-1)==9 && nc_jl_find(j,3,0)==-1);
    NcJt *t=nc_jl_tree(j,0);
    assert(t && t->rows[1].value==11 && !strcmp(nc_jt_label(t,1),"\"ёж\": 7"));
    nc_jt_free(t);
    t=nc_jl_tree(j,2);
    assert(t && t->data==v->data+v->offset[2] && t->rows[1].value==2);
    assert(!strcmp(nc_jt_label(t,1),"[0] 9007199254740993"));
    nc_jt_free(t);
    t=nc_jl_tree(j,7);
    assert(t && !strcmp(nc_jt_label(t,0),"\"\\ud83d\\ude00\\n\""));
    nc_jt_free(t);
    release(j,v,mixed);

    assert(!load("\"\xed\xa0\x80\"",5));  /* raw UTF-8 surrogate */
    v=load("",0);
    j=nc_jl_new(v);
    assert(j && !j->count && !nc_jl_tree(j,0) && nc_jl_find(j,-1,1)==-1);
    release(j,v,"");

    const int limit=4194304;
    char *data=malloc(limit+1);
    assert(data);
    memset(data,'\n',limit+1);
    assert(!load(data,limit+1));
    v=load(data,limit);
    j=nc_jl_new(v);
    assert(j && j->count==limit && !nc_jl_step(j) && j->done==8192);
    while (j->done<limit) assert(nc_jl_step(j)>=0);
    assert(j->errors==limit && nc_jl_bad(j,limit-1)==0);
    release(j,v,data);

    /* A record may exceed the byte budget. Its neighbours remain isolated. */
    memset(data,' ',limit);
    memcpy(data,"1\n",2);
    memcpy(data+limit-4,"2\r3\n",4);
    v=load(data,limit);
    j=nc_jl_new(v);
    assert(j && j->count==3 && !nc_jl_step(j) && j->done==1);
    assert(!nc_jl_step(j) && j->done==2 && nc_jl_step(j)==1 && !j->errors);
    t=nc_jl_tree(j,1);
    assert(t && t->rows[0].value==limit-6 && !strcmp(nc_jt_label(t,0),"2"));
    nc_jt_free(t);
    release(j,v,data);
    free(data);
    assert(!unlink(path) && !chdir("/") && !rmdir(dir));
    puts("PASS JSON Lines, record isolation, error offsets, UTF-8, limits and source bytes");
    return 0;
}
