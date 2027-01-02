#define NC_IMPLEMENTATION
#include "host.h"
#include "port.h"

static int result(int rc) {
    if (rc>=0) return rc;
    errno=-rc;
    return -1;
}
static char *child_cwd;
static char **original;
static int child_fds[3], session;
static unsigned child_alarm;
/* Tool sets the child's deadline between fork and exec. */
unsigned alarm(unsigned seconds) {
    if (!original) {errno=ENOTSUP;return 0;}
    unsigned previous=child_alarm;
    child_alarm=seconds;
    return previous;
}
jmp_buf nc_return_to_parent;
int nc_spawn_pid;

__attribute__((constructor)) static void init_workdir(void) {
    char cwd[PATH_MAX];
    if (nc_cwd(cwd,sizeof cwd)<0 || chdir(cwd)) {
        perror("Commander cwd");
        exit(2);
    }
}

int nc_posix_begin(void) {
    if (original) {errno=EBUSY;return -1;}
    size_t n=0;
    while(environ[n]) ++n;
    char **copy=malloc((n+1)*sizeof(*copy));
    if (!copy) return -1;
    memcpy(copy,environ,(n+1)*sizeof(*copy));
    original=environ;
    environ=copy;
    child_cwd=NULL;
    child_fds[0]=0;child_fds[1]=1;child_fds[2]=2;
    session=0;child_alarm=0;
    nc_sys(30,0,0,0,0);
    return 0;
}
static _Noreturn void parent(int pid) {
    nc_sys(31,0,0,0,0);
    free(environ);
    environ=original;original=NULL;
    free(child_cwd);child_cwd=NULL;
    nc_spawn_pid=pid;
    longjmp(nc_return_to_parent,1);
}
int nc_posix_setsid(void) {
    if(!original) {errno=EPERM;return -1;}
    session=1;return nc_getpid();
}
int nc_posix_chdir(const char *dir) {
    if(!original) return chdir(dir);
    free(child_cwd);child_cwd=strdup(dir);
    return child_cwd?0:-1;
}
int nc_posix_dup2(int fd,int dest) {
    if(!original || dest<0 || dest>2) {errno=EINVAL;return -1;}
    child_fds[dest]=fd;return dest;
}
int nc_posix_close(int fd) {
    /* Parent descriptors must survive construction of the child actions.
       Non-stdio descriptors on the host are always close-on-exec. */
    if(original) return result(nc_sys(32,fd,0,0,0));
    return close(fd);
}
void nc_spawn_exit(int code) {
    if(!original) _exit(code);
    errno=ENOEXEC;
    parent(-1);
}
/* A WASI process owns its logical cwd. Node worker threads cannot chdir. */
static const char *absolute(const char *path,char *buf) {
    if(path && *path=='/') return path;
    if(!getcwd(buf,PATH_MAX)) return NULL;
    if(!path) return buf;
    size_t n=strlen(buf),m=strlen(path);
    if(n+m+2>PATH_MAX) {errno=ENAMETOOLONG;return NULL;}
    if(n>1) buf[n++]='/';
    memcpy(buf+n,path,m+1);
    return buf;
}
int nc_posix_execv(const char *path, char *const argv[]) {
    if(!original) {errno=EPERM;return -1;}
    char cwd[PATH_MAX];
    const char *dir=absolute(child_cwd,cwd);
    int pid=dir?result(nc_start(path,argv,environ,dir,child_fds,session,child_alarm)):-1;
    parent(pid);
}
int nc_posix_execl(const char *path,const char *arg,...) {
    char *args[32]; size_t n=0;
    va_list ap; va_start(ap,arg);
    while(arg && n<31) {args[n++]=(char*)arg;arg=va_arg(ap,const char*);}
    va_end(ap);
    if (arg) {errno=E2BIG;return -1;}
    args[n]=NULL;
    return nc_posix_execv(path,args);
}
int pipe(int fds[2]) {return result(nc_sys(1,(int)fds,0,0,0));}
int posix_openpt(int flags) {return result(nc_sys(2,flags,0,0,0));}
int grantpt(int fd) {return result(nc_sys(3,fd,0,0,0));}
int unlockpt(int fd) {return result(nc_sys(4,fd,0,0,0));}
char *ptsname(int fd) {
    static char path[PATH_MAX];
    return result(nc_sys(5,fd,(int)path,sizeof path,0))<0 ? NULL : path;
}
int nc_posix_ioctl(int fd,unsigned long op,void *arg) {
    if(op==TIOCSCTTY && original && session) {session=2;return 0;}
    if(op==TIOCSWINSZ && arg) {
        struct winsize *s=arg;
        return result(nc_sys(6,fd,s->ws_row,s->ws_col,0));
    }
    return ioctl(fd,op,arg);
}
pid_t tcgetpgrp(int fd) {return result(nc_sys(7,fd,0,0,0));}
pid_t getpgrp(void) {return result(nc_sys(8,0,0,0,0));}
pid_t nc_getpid(void) {return result(nc_sys(33,0,0,0,0));}
int nc_posix_fcntl(int fd,int cmd,...) {
    int arg=0;
    if (cmd!=F_GETFL && cmd!=F_GETFD) {
        va_list ap;va_start(ap,cmd);arg=va_arg(ap,int);va_end(ap);
    }
    return result(nc_sys(9,fd,cmd,arg,0));
}
pid_t waitpid(pid_t pid,int *status,int options) {
    return result(nc_sys(11,pid,(int)status,options&WNOHANG,0));
}
int kill(pid_t pid,int sig) {return result(nc_sys(12,pid,sig,0,0));}
int nc_posix_poll(struct pollfd *fds,nfds_t n,int timeout) {
    if (!n || (n==1 && fds[0].fd==0)) return poll(fds,n,timeout);
    int ready=0;
    for(nfds_t i=0;i<n;i++) {
        int r=fds[i].fd<0 ? 0 : result(nc_sys(13,fds[i].fd,fds[i].events,n==1?timeout:0,0));
        if(r<0) return -1;
        fds[i].revents=r;if(r) ready++;
    }
    if (!ready && n>1 && timeout) {
        struct timespec start,now,pause={0,1000000};
        clock_gettime(CLOCK_MONOTONIC,&start);
        do {
            nanosleep(&pause,NULL);
            ready=nc_posix_poll(fds,n,0);
            clock_gettime(CLOCK_MONOTONIC,&now);
        } while (!ready && (timeout<0 || (now.tv_sec-start.tv_sec)*1000+(now.tv_nsec-start.tv_nsec)/1000000<timeout));
    }
    return ready;
}
int sigaction(int sig,const struct sigaction *act,struct sigaction *old) {
    if (sig!=SIGPIPE || !act || act->sa_flags) {errno=EINVAL;return -1;}
    void (*prev)(int)=signal(sig,act->sa_handler);
    if(prev==SIG_ERR) return -1;
    if(old) {memset(old,0,sizeof(*old));old->sa_handler=prev;}
    return 0;
}
uid_t geteuid(void) {return (uid_t)nc_sys(34,0,0,0,0);}
mode_t umask(mode_t mask) {return (mode_t)nc_sys(35,mask,0,0,0);}
int mkfifoat(int fd,const char *name,mode_t mode) {return result(nc_sys(21,fd,(int)name,mode,0));}
int nc_posix_rename(int src,const char *a,int dst,const char *b,unsigned flags) {
    if(flags!=RENAME_NOREPLACE) {errno=EINVAL;return -1;}
    return result(nc_sys(22,src,(int)a,dst,(int)b));
}
int nc_posix_stat(int fd,const char *name,struct stat *s,int flags) {
    uint64_t a[15];
    char resolved[PATH_MAX];
    if(fd==AT_FDCWD && name && *name && !(name=absolute(name,resolved))) return -1;
    if (result(nc_meta(fd,name,flags,a))<0) return -1;
    memset(s,0,sizeof *s);
    s->st_dev=a[0];s->st_ino=a[1];s->st_mode=a[2];s->st_nlink=a[3];
    s->st_uid=a[4];s->st_gid=a[5];s->st_size=a[6];s->st_blksize=a[7];s->st_blocks=a[8];
    s->st_atim=(struct timespec){a[9],a[10]};
    s->st_mtim=(struct timespec){a[11],a[12]};
    s->st_ctim=(struct timespec){a[13],a[14]};
    return 0;
}
int getpwuid_r(uid_t id,struct passwd *pw,char *b,size_t n,struct passwd **out) {
    int rc=nc_account(id,0,b,n);
    *out=NULL;
    if(rc<0) return -rc==ENOENT?0:-rc;
    memset(pw,0,sizeof *pw);pw->pw_uid=id;pw->pw_name=b;*out=pw;return 0;
}
int getgrgid_r(gid_t id,struct group *gr,char *b,size_t n,struct group **out) {
    int rc=nc_account(id,1,b,n);
    *out=NULL;
    if(rc<0) return -rc==ENOENT?0:-rc;
    memset(gr,0,sizeof *gr);gr->gr_gid=id;gr->gr_name=b;*out=gr;return 0;
}
int sched_get_priority_min(int policy) {return result(nc_sys(28,0,policy,0,0));}
int sched_get_priority_max(int policy) {return result(nc_sys(28,1,policy,0,0));}

/* A preview-1 worker inherits its host scheduling policy. The optional
 * miniaudio priority boost must be declined on a single-threaded guest. */
int pthread_attr_setinheritsched(pthread_attr_t *attr,int policy) {
    if(!attr || (policy!=PTHREAD_EXPLICIT_SCHED && policy!=PTHREAD_INHERIT_SCHED))return EINVAL;
    return policy==PTHREAD_INHERIT_SCHED?0:ENOTSUP;
}
