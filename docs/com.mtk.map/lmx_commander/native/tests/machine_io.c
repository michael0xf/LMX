/* Local side of a machine transfer. In native/ on Linux:
 *   cc -D_GNU_SOURCE -I. tests/machine_io.c -o /tmp/check-io
 *   /tmp/check-io
 * macOS: add -D_DARWIN_C_SOURCE. On Windows 10+:
 *   tcc -Iwin -I. tests/machine_io.c -o check-io.exe
 *   check-io.exe
 * Run in a writable directory. The test creates its own fresh subdirectory.
 * Failed assertions leave that directory available for inspection. */
#ifdef NDEBUG
#error Assertions required
#endif
#include <port_machine_io.h>
#include <assert.h>
int main(void) {
    char root[1024],out[1200],alias[1200],edit[4096],name[4096],data[2*NM_BLOCK+1];
#ifdef _WIN32
    WCHAR cwd[512];
    DWORD count=GetCurrentDirectoryW(512,cwd);
    assert(count && count<512);
    root[0]='/';
    assert(WideCharToMultiByte(CP_UTF8,0,cwd,-1,root+1,sizeof root-1,NULL,NULL));
    for (char *p=root;*p;++p) if (*p=='\\') *p='/';
#else
    assert(getcwd(root,sizeof root));
#endif
    int parent=nm_directory(root);
    char fixture[48];
    assert(parent>=0 && nm_name(fixture) && !mkdirat(parent,fixture,0700));
    assert(strlen(root)+strlen(fixture)+2<sizeof root);
    if (root[strlen(root)-1]!='/') strcat(root,"/");
    strcat(root,fixture);
    memset(data,'a',sizeof data-1);
    data[sizeof data-1]=0;
    snprintf(out,sizeof out,"%s/file",root);
    snprintf(alias,sizeof alias,"%s/alias",root);
    assert(nm_target(out));
    assert(!nm_append(-1,"ff") && !nm_append(0,"ff0") && !nm_append(0,"afgg"));
    assert(nm_append(0,data) && !nm_append(0,data));
    assert(nm_append(NM_BLOCK,"00ff10"));
#ifndef _WIN32
    assert(access(out,F_OK)<0);
#endif
    assert(nm_publish() && !nm_target(out));
    assert(nm_source(out) && nm_size()==NM_BLOCK+3);
    assert(!strcmp(nm_read(0),data) && !strcmp(nm_read(0),data));
    assert(!strcmp(nm_read(NM_BLOCK),"00ff10"));
    assert(!nm_read(-1) && !nm_read(NM_BLOCK+4));
    assert(!*nm_read(NM_BLOCK+3));
    assert(nm_erase_source());
    nm_abandon();
    assert(nm_target(out) && nm_append(0,"aa"));
    nm_abandon();
    assert(!nm_source(out));
#ifndef _WIN32
    assert(!symlink("absent",alias) && !nm_source(alias) && !nm_target(alias));
    assert(!unlink(alias));
    assert(nm_target(out) && nm_append(0,"1234"));
    FILE *f=fopen(out,"wb");
    assert(f && fputs("X",f)>=0 && !fclose(f));
    assert(!nm_publish());
    nm_abandon();
    assert(nm_source(out) && !strcmp(nm_read(0),"58"));
    f=fopen(out,"ab");
    assert(f && fputs("Y",f)>=0 && !fclose(f));
    assert(!nm_read(0) && !nm_erase_source());
    assert(!rename(out,alias) && !nm_erase_source());
    assert(!unlink(alias));
    nm_abandon();
#endif
    char *path=nm_scratch("../sample.lmx");
    assert(path && strstr(path,"view.lmx"));
    strcpy(name,path);
    assert(nm_append(0,"616263") && nm_publish());
#ifndef _WIN32
    assert(access(name,R_OK)==0);
    strcpy(edit,name);
    strcpy(strrchr(edit,'/')+1,"edit");
    f=fopen(edit,"wb");
    assert(f && fputs("hello",f)>=0 && !fclose(f) && !rename(edit,name));
    assert(nm_source(path) && nm_size()==5 && !strcmp(nm_read(0),"68656c6c6f"));
#else
    (void)edit;
    assert(nm_source(path) && nm_size()==3 && !strcmp(nm_read(0),"616263"));
#endif
    nm_abandon();
    assert(nm_source(path));
    nm_release();
    assert(!nm_source(name));
    path=nm_scratch("txt");
    assert(path && nm_append(0,"") && nm_publish() && nm_source(path) && !*nm_read(0));
    nm_release();
    assert(nm_scratch("bad/sec") && !strcmp(nm_view.leaf,"view"));
    nm_release();
    assert(!unlinkat(parent,fixture,AT_REMOVEDIR));
    close(parent);
    puts("PASS local transfer offsets, scratch reuse and release, exclusive publication");
}
