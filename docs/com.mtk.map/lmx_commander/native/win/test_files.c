/* Windows 10+ on local NTFS. In a writable directory:
 * tcc -Iwin win/test_files.c -o test_files.exe -lkernel32
 * test_files.exe
 * A failed assertion leaves the new fixture directory for inspection. */
#include <port_files.h>
#include <stddef.h>

#define CHECK(expr) do { if (!(expr)) { \
    fprintf(stderr,"line %d: %s (errno %d, win32 %lu)\n", \
            __LINE__,#expr,errno,GetLastError()); return 1; \
} } while (0)
typedef BOOLEAN (WINAPI *MakeLink)(const WCHAR *,const WCHAR *,DWORD);

int main(void) {
    const char *leaf="проверка-文.txt";
    const char *part="0123456789-abcdefghijklmnopqrstuvwxyz";
    int top,base,dir,up,fd,second,n,i,count,stack[10],found=0;
    char fixture[64],data[6]={0},*path,*cwd,*parent;
    struct dirent **entries;
    CmdFsStat a,b;
    WCHAR *w;
    MakeLink make_link=(MakeLink)GetProcAddress(GetModuleHandleW(L"kernel32.dll"),"CreateSymbolicLinkW");

    /* Layouts used with ntdll, including alignment on 64-bit builds. */
    CHECK(sizeof(WCHAR)==2 && sizeof(LONG)==4 && sizeof(NcIos)==2*sizeof(void*));
    CHECK(offsetof(NcRow,name)==64 && offsetof(NcBasic,attributes)==32);
    CHECK(offsetof(NcRename,name)==2*sizeof(void*)+4);
    CHECK(sizeof(NcObject)==6*sizeof(void*));
    cwd=realpath(".",NULL);
    CHECK(cwd && cwd[0]=='/' && cwd[2]==':');
    parent=realpath("/C:/..",NULL);
    CHECK(parent && !strcmp(parent,"/"));
    free(parent);
    parent=realpath("d:\\path\\file\\..\\каталог",NULL);
    CHECK(parent && !strcmp(parent,"/D:/path/каталог"));
    free(parent);
    CHECK(!nc_win_path("/") && !nc_win_path("//server/share"));
    CHECK(!nc_win_path("/C:/dir/name:stream") && !nc_win_path("C:relative"));
    CHECK(!nc_win_path("/C:/\xff"));
    count=scandir("/",&entries,0,0);
    CHECK(count>0);
    for (i=0;i<count;i++) {
        CHECK(entries[i]->d_type==DT_DIR);
        if (!strncmp(entries[i]->d_name,cwd+1,2)) found=1;
        free(entries[i]);
    }
    free(entries);
    CHECK(found);

    top=openat(AT_FDCWD,"/",O_RDONLY|O_DIRECTORY);
    CHECK(top>=0);
    fixture[0]=cwd[1]; fixture[1]=':'; fixture[2]=0;
    base=openat(top,fixture,O_RDONLY|O_DIRECTORY);
    CHECK(base>=0 && close(base)==0 && close(top)==0);
    base=open(".",O_RDONLY|O_DIRECTORY);
    CHECK(base>=0);
    sprintf(fixture,"nc-test-%lu-%lu",GetCurrentProcessId(),GetTickCount());
    CHECK(mkdirat(base,fixture,0700)==0);
    stack[0]=openat(base,fixture,O_DIRECTORY);
    CHECK(stack[0]>=0);
    path=malloc(strlen(cwd)+512);
    CHECK(path);
    sprintf(path,"%s/%s",cwd,fixture);
    free(cwd);
    for (i=1;i<=9;i++) {
        CHECK(mkdirat(stack[i-1],part,0700)==0);
        stack[i]=openat(stack[i-1],part,O_DIRECTORY);
        CHECK(stack[i]>=0);
        strcat(path,"/"); strcat(path,part);
    }
    dir=stack[9];
    w=nc_win_path(path);
    CHECK(w && wcslen(w)>260);
    free(w);
    CHECK(stat(path,&a)==0 && S_ISDIR(a.st_mode));
    CHECK(fstat(dir,&b)==0 && a.st_dev==b.st_dev && a.st_ino==b.st_ino);
    up=openat(dir,"..",O_DIRECTORY);
    CHECK(up>=0 && fstat(up,&a)==0 && fstat(stack[8],&b)==0 && a.st_ino==b.st_ino);
    CHECK(close(up)==0);
    second=fcntl(dir,F_DUPFD_CLOEXEC,0);
    CHECK(second>=0 && close(second)==0);

    CHECK(openat(dir,"../x",O_RDONLY)<0 && errno==EINVAL);
    CHECK(openat(dir,"x\\y",O_RDONLY)<0 && errno==EINVAL);
    CHECK(openat(dir,"x:stream",O_RDONLY)<0 && errno==EINVAL);
    fd=openat(dir,leaf,O_WRONLY|O_CREAT|O_EXCL,0600);
    CHECK(fd>=0 && _write(fd,"hello",5)==5 && fsync(fd)==0);
    CHECK(fstat(fd,&a)==0 && a.st_size==5);
    CHECK(fchmod(fd,0666)==0 && close(fd)==0);
    CHECK(openat(dir,leaf,O_WRONLY|O_CREAT|O_EXCL,0600)<0 && errno==EEXIST);
    CHECK(fstatat(dir,leaf,&b,AT_SYMLINK_NOFOLLOW)==0 && b.st_ino==a.st_ino);
    fd=openat(dir,leaf,O_RDONLY|O_NOFOLLOW);
    CHECK(fd>=0 && pread(fd,data,2,2)==2 && !strcmp(data,"ll"));
    CHECK(_read(fd,data,5)==5 && !strcmp(data,"hello"));

    count=scandir(path,&entries,0,0);
    CHECK(count==2);
    CHECK(!strcmp(entries[0]->d_name,"..") && !strcmp(entries[1]->d_name,leaf));
    for (i=0;i<count;i++) free(entries[i]);
    free(entries);
    n=openat(dir,"draft",O_CREAT|O_EXCL|O_WRONLY,0600);
    CHECK(n>=0 && _write(n,"new",3)==3 && close(n)==0);
    CHECK(nc_rename_exclusive(dir,"draft",dir,leaf)<0 && errno==EEXIST);
    CHECK(nc_rename_exclusive(dir,"draft",dir,"ready")==0);
    CHECK(renameat(dir,"ready",dir,leaf)==0);
    CHECK(fstatat(dir,leaf,&b,AT_SYMLINK_NOFOLLOW)==0 && b.st_size==3 && a.st_ino!=b.st_ino);
    CHECK(close(fd)==0);

    strcat(path,"/link");
    w=nc_win_path(path);
    CHECK(w);
    if (make_link && make_link(w,L"..",3)) {
        CHECK(openat(dir,"link",O_DIRECTORY|O_NOFOLLOW)<0);
        CHECK(open(path,O_DIRECTORY)<0);
        CHECK(unlinkat(dir,"link",AT_REMOVEDIR)<0);
        CHECK(RemoveDirectoryW(w));
        puts("reparse check passed");
    } else puts("reparse check skipped: cannot create a symbolic link");
    free(w);
    free(path);

    CHECK(unlinkat(dir,leaf,0)==0);
    for (i=9;i>0;i--) {
        CHECK(close(stack[i])==0);
        CHECK(unlinkat(stack[i-1],part,AT_REMOVEDIR)==0);
    }
    CHECK(close(stack[0])==0 && unlinkat(base,fixture,AT_REMOVEDIR)==0 && close(base)==0);
    puts("Commander file checks passed");
    return 0;
}
