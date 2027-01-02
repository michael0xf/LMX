#include "host.h"
#include "port.h"
#include <dirent.h>
#define CHECK(e) do {if(!(e)) {perror(#e);return 1;}}while(0)
int main(int argc,char **argv) {
    char buf[PATH_MAX];
    /* The same midnight UTC falls on the previous date in New York. */
    const time_t winter=1704067200, summer=1719792000;
    struct tm local;
    CHECK(localtime_r(&winter,&local) && local.tm_hour==19 && local.tm_mday==31 &&
          local.tm_mon==11 && local.tm_year==123 && local.tm_gmtoff==-18000);
    CHECK(localtime_r(&summer,&local) && local.tm_hour==20 && local.tm_mday==30 &&
          local.tm_mon==5 && local.tm_year==124 && local.tm_gmtoff==-14400);
    CHECK(gmtime_r(&summer,&local) && local.tm_hour==0 && local.tm_mday==1);
    CHECK(argc==2 && getcwd(buf,sizeof buf) && !strcmp(buf,argv[1]));
    CHECK(!mkdir("left",0700) && !mkdir("right",0700));
    int left=open("left",O_DIRECTORY|O_RDONLY),right=open("right",O_DIRECTORY|O_RDONLY);
    CHECK(left>=3 && right>=3);
    CHECK(!mkdirat(left,"sub",0700));
    CHECK(!renameat2(left,"sub",right,"sub",RENAME_NOREPLACE));
    CHECK(!mkdirat(left,"sub",0700));
    CHECK(renameat2(left,"sub",right,"sub",RENAME_NOREPLACE)<0 && errno==EEXIST);
    int f=openat(left,"hello",O_WRONLY|O_CREAT|O_NOFOLLOW|O_EXCL,0600);
    CHECK(f>=0 && write(f,"abc",3)==3 && !close(f));
    struct stat info;
    CHECK(!fstatat(left,"hello",&info,AT_SYMLINK_NOFOLLOW) && S_ISREG(info.st_mode) && info.st_size==3);
    DIR *dir=opendir("left");CHECK(dir);
    struct dirent *item;int found=0;
    while((item=readdir(dir))) if(!strcmp(item->d_name,"hello")) found=1;
    CHECK(!closedir(dir) && found);
    CHECK(!mkfifoat(left,"fifo",0600));
    CHECK(!fstatat(left,"fifo",&info,AT_SYMLINK_NOFOLLOW) && S_ISFIFO(info.st_mode));
    int ends[2];
    CHECK(pipe(ends)==0);
    pid_t child=fork();
    if(!child) {
        close(ends[0]);
        if(setsid()<0||dup2(ends[1],1)!=1||chdir("left"))_exit(1);
        close(ends[1]);
        execl("/bin/sh","sh","-c","cat hello",(char*)0);
        _exit(2);
    }
    CHECK(child>0 && !close(ends[1]));
    int status=0;
    CHECK(waitpid(child,&status,0)==child && WIFEXITED(status) && !WEXITSTATUS(status));
    CHECK(read(ends[0],buf,4)==3&&!memcmp(buf,"abc",3));
    CHECK(!close(ends[0]));
    int master=posix_openpt(O_RDWR|O_NOCTTY);
    CHECK(master>=0 && !grantpt(master) && !unlockpt(master));
    char *path=ptsname(master);CHECK(path);
    int slave=open(path,O_RDWR|O_NOCTTY);
    struct winsize shape={.ws_col=91,.ws_row=27};
    CHECK(slave>=0 && !ioctl(slave,TIOCSWINSZ,&shape));
    child=fork();
    if(!child) {
        close(master);
        if(setsid()<0 || ioctl(slave,TIOCSCTTY,0)<0 || dup2(slave,0)<0 ||
           dup2(slave,1)<0 || dup2(slave,2)<0)_exit(1);
        close(slave);
        execl("/bin/sh","sh","-c","stty size",(char*)0);
        _exit(2);
    }
    CHECK(child>0 && !close(slave));
    CHECK(waitpid(child,&status,0)==child&&!status);
    CHECK(read(master,buf,64)>=5&&!memcmp(buf,"27 91",5));
    CHECK(!close(master));CHECK(!close(left));CHECK(!close(right));
    puts("WASI directory, exclusive moves, FIFO, shell pipes and PTY passed");
    return 0;
}
