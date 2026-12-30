/* Run only on boot.sh's disposable FAT volume. */
#include "fs.h"
#include <port_local.h>
#include <port_links.h>
#include <port_state.h>
#define TEST(expr) do { if (!(expr)) { printf("line %d %s, errno %d\n",__LINE__,#expr,errno);return 1;} } while(0)
int main(void) {
    char path[8192],bytes[64],kind[16],name[8192];
    int root=nc_dos_root("/dev/c/work/text.txt");
    TEST(root>=0 && nc_dos_prefix("/dev/c/work/text.txt")==6);
    TEST(!mkdirat(root,"work",0700));
    int parent=openat(root,"work",O_DIRECTORY|O_RDONLY);
    TEST(parent>=0 && mkdirat(parent,"app",0700)==0);
    int dir=openat(parent,"app",O_DIRECTORY|O_RDONLY|O_NOFOLLOW);
    TEST(dir>=0);
    int dupdir=fcntl(dir,F_DUPFD_CLOEXEC,0);
    TEST(dupdir>=0 && __get_fd_name(dupdir));
    close(dupdir);
    int up=openat(dir,"..",O_DIRECTORY|O_RDONLY);
    TEST(up>=0);
    struct stat a,b;
    TEST(!fstat(up,&a) && !fstat(parent,&b) && nm_identity(&a,&b));
    TEST(!fstat(dir,&a) && !nm_identity(&a,&b));
    TEST(openat(dir,"../x",O_CREAT|O_EXCL|O_WRONLY,0600)<0);
    close(up);
    up=openat(root,"..",O_DIRECTORY|O_RDONLY);
    TEST(up>=0 && !fstat(up,&a) && !fstat(root,&b) && nm_identity(&a,&b));
    close(up);
    int fd=openat(parent,"a.txt",O_CREAT|O_EXCL|O_WRONLY,0600);
    TEST(fd>=0 && !fstat(fd,&a));
    TEST(fd>=0 && nc_dos_write_part(fd,"a\nb\032",4,&a)==4);
    TEST(!fsync(fd) && !fstat(fd,&b) && nm_named(parent,"a.txt",fd));
    TEST(nm_identity(&a,&b) && fchmod(fd,0600)==0);
    TEST(!close(fd));
    TEST(nc_rename_exclusive(parent,"a.txt",dir,"b.txt")==0);
    fd=openat(dir,"b.txt",O_RDONLY);
    TEST(fd>=0 && read(fd,bytes,10)==4 && !memcmp(bytes,"a\nb\032",4));
    TEST(nm_named(dir,"b.txt",fd));
    TEST(!fstat(fd,&b) && nm_identity(&a,&b));
    close(fd);
    fd=openat(parent,"a.txt",O_CREAT|O_EXCL|O_WRONLY,0600);
    TEST(fd>=0 && !close(fd));
    TEST(nc_rename_exclusive(parent,"a.txt",dir,"b.txt")<0 && errno==EEXIST);
    TEST(!fstatat(dir,"b.txt",&a,AT_SYMLINK_NOFOLLOW) && a.st_size==4);
    TEST(!fstatat(parent,"a.txt",&b,AT_SYMLINK_NOFOLLOW) && b.st_size==0);
    TEST(!unlinkat(parent,"a.txt",0) && !unlinkat(dir,"b.txt",0));
    close(dir);
    TEST(!unlinkat(parent,"app",AT_REMOVEDIR));
    close(parent);
    close(root);
    TEST(realpath("c:/work",path) && !strcasecmp(path,"/dev/c/work"));
    NcLinks links;
    TEST(nc_link_directory(&links));
    nc_link_write(&links,"Calculator","application","CALC");
    nc_link_write(&links,"Math","application","MATH");
    close(links.app);
    close(links.known);
    TEST(nc_link_read(links.path,"calc.lnk",kind,name) && !strcmp(name,"CALC"));
    TEST(nc_link_read(links.path,"math.lnk",kind,name) && !strcmp(name,"MATH"));
    const char first[]="workspace: \"LMX Commander\"\n", second[]="workspace: \"LMX Commander\"\nposition: 3\n";
    TEST(nc_state_write(first,strlen(first)));
    TEST(nc_state_write(second,strlen(second)));
    char *result=nc_state_read(NULL,NULL);
    TEST(result && !strcmp(result,second));
    free(result);
    puts("FAT roots, parents, binary I/O, exclusive rename, links, state OK");
    return 0;
}
