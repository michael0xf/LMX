/* Process and directory primitives unavailable on the Windows target. */
#include <unistd.h>
#include <fcntl.h>
#include <time.h>
#include <sys/stat.h>
#include <sys/ioctl.h>
#include <sys/wait.h>
#include <dirent.h>
#include <signal.h>
#include <errno.h>
#include <poll.h>
#ifdef __APPLE__
#include <util.h>
#define SC_LANG "LANG=en_US.UTF-8"
#else
#include <pty.h>
#define SC_LANG "LANG=C.UTF-8"
#endif

static char sc_root[4096], sc_tmp[4096];
static struct { pid_t pid; int in, out; } sc_procs[7];

static unsigned sc_tick(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return (unsigned)(t.tv_sec * 1000u + t.tv_nsec/1000000);
}

static int sc_prepare(void) {
    const char *root=getenv("LMX_CHECK_KIT");
    const char *base=getenv("LMX_CHECK_DATA");
    char dir[4096];
    if (!root || root[0]!='/' || !realpath(root, sc_root)) return 0;
    if (!base || base[0]!='/') return 0;
    umask(077);
    signal(SIGPIPE,SIG_IGN);
    if (snprintf(dir,sizeof dir,"%s/mix-check-XXXXXXXX",base)>=(int)sizeof dir ||
        !mkdtemp(dir)) return 0;
    if (!realpath(dir,sc_tmp) || chdir(sc_tmp)) { rmdir(dir); sc_tmp[0]=0; return 0; }
    return !mkdir("Left",0700) && !mkdir("Right",0700);
}

static int sc_clear(const char *dir) {
    DIR *d=opendir(dir);
    struct dirent *e;
    int ok=1;
    if (!d) return 0;
    while ((e=readdir(d))) {
        char path[4096];
        struct stat info;
        if (!strcmp(e->d_name,".") || !strcmp(e->d_name,"..")) continue;
        if (snprintf(path,sizeof path,"%s/%s",dir,e->d_name)>=(int)sizeof path ||
            lstat(path,&info) || !(S_ISDIR(info.st_mode)?sc_clear(path):!unlink(path))) ok=0;
    }
    closedir(d);
    return !rmdir(dir) && ok;
}

static int sc_remove(void) {
    return !sc_tmp[0] || (!chdir("/") && sc_clear(sc_tmp));
}

/* A verb with a file, an installer command or a loopback address and port.
   Pass an explicit environment, even for the first launcher process. */
static int sc_spawn(int slot,int tty,const char *rel,const char *home,
                    const char *verb,const char *ip,const char *port,const char *key) {
    char exe[8192],profile[8192],folder[8192],location[8192],channel[8192],endpoint[64];
    char *env[]={"PATH=","TERM=xterm-256color",SC_LANG,"LMX_LEFT=Left",
        "LMX_RIGHT=Right",folder,profile,location,NULL,NULL,NULL,NULL,NULL};
    int in[2],out[2],pt=-1;
    struct winsize size={32,110,0,0};
    pid_t pid;
    snprintf(exe,sizeof exe,"%s/%s",sc_root,rel);
    snprintf(folder,sizeof folder,"HOME=%s",sc_tmp);
    snprintf(location,sizeof location,"LMX_APP_DIR=%s",sc_tmp);
    snprintf(profile,sizeof profile,"LMX_KIT_HOME=%s/%s",sc_tmp,home);
    if (key) {
        snprintf(channel,sizeof channel,"LMX_TREE_CHANNEL=%s/%s/%s",sc_tmp,home,key);
        snprintf(endpoint,sizeof endpoint,"LMX_TREE_PORT=%s",port);
        env[8]=channel; env[9]=endpoint;
        env[10]="LMX_TREE_IP=127.0.0.1"; env[11]="LMX_TREE_MODE=panel";
    }
    /* Only Commander's panel is attached to the plain terminal. */
    if (slot==3) env[1]="TERM=dumb";
    if (tty) pid=forkpty(&pt,NULL,NULL,&size);
    else {
        if (pipe(in)) return 0;
        if (pipe(out)) { close(in[0]); close(in[1]); return 0; }
        pid=fork();
    }
    if (pid==0) {
        char *argv[]={exe,(char *)verb,(char *)ip,(char *)port,NULL};
        signal(SIGPIPE,SIG_DFL);
        if (!tty) {
            int nullfd=open("/dev/null",O_WRONLY);
            if (dup2(in[0],0)<0 || dup2(out[1],1)<0 || dup2(nullfd,2)<0) _exit(126);
            close(nullfd);
            close(in[0]); close(in[1]); close(out[0]); close(out[1]);
        }
        execve(exe,argv,env);
        _exit(127);
    }
    if (!tty) { close(in[0]); close(out[1]); }
    if (pid<0) {
        if (!tty) { close(in[1]); close(out[0]); }
        return 0;
    }
    sc_procs[slot].pid=pid;
    sc_procs[slot].in=tty?pt:in[1];
    sc_procs[slot].out=tty?pt:out[0];
    return !fcntl(sc_procs[slot].in,F_SETFD,FD_CLOEXEC) &&
           !fcntl(sc_procs[slot].out,F_SETFD,FD_CLOEXEC);
}
static int sc_receive(int slot,char *buf,int n) {
    struct pollfd fd={sc_procs[slot].out,POLLIN,0};
    int ready=poll(&fd,1,25);
    if (ready<0 && errno==EINTR) return 0;
    if (ready<=0) return ready;
    n=(int)read(fd.fd,buf,(size_t)n);
    return n>0?n:-1;
}
static int sc_input(int slot,const char *data,int n) {
    struct pollfd fd={sc_procs[slot].in,POLLOUT,0};
    if (poll(&fd,1,2000)!=1) return 0;
    return write(fd.fd,data,n)==n;
}
static int sc_stop(int slot,int cancel) {
    int status;
    unsigned start=sc_tick();
    pid_t pid=sc_procs[slot].pid,done;
    if (!pid) return cancel;
    do {
        if (cancel || sc_tick()-start>SC_WAIT_MS) kill(pid,SIGKILL);
        done=waitpid(pid,&status,WNOHANG);
        if (done<0 && errno==EINTR) done=0;
        if (!done) poll(NULL,0,10);
    } while (!done);
    close(sc_procs[slot].in);
    if (sc_procs[slot].in!=sc_procs[slot].out) close(sc_procs[slot].out);
    sc_procs[slot].pid=0;
    return done==pid && (cancel || (WIFEXITED(status) && WEXITSTATUS(status)==0));
}
