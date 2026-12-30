#ifndef LMX_DOS_PORT_SESSIONS_H
#define LMX_DOS_PORT_SESSIONS_H
#include <io.h>
#include <port_apps.h>
#include "oem.h"
extern char **environ;
extern int lmx_dos_random(void *,size_t);

/* EXEC is synchronous. A slot owns the captured byte stream until the
   original NcSessions pump drains it. No fake PIDs and no private IPC. */
typedef struct { int fd; char path[PATH_MAX+8]; } NcDosStream;
typedef struct {
    NcDosStream in,out;
    char *cwd,*arg;
    const unsigned short *page;
    int script,app,tty,snapshot,eof,done,status;
} NcDosJob;
static NcDosJob nc_dos_jobs[18];
static NcDosJob *nc_dos_job(int slot) {
    return slot>0 && slot<18 && nc_dos_jobs[slot].arg ? nc_dos_jobs+slot : NULL;
}
static void nc_dos_discard(NcDosStream *f) {
    if (f->fd>=0) {
        close(f->fd);
        unlink(f->path);
        f->fd=-1;
    }
}
static int nc_dos_stream(NcDosStream *f) {
    static unsigned long serial;
    for (int i=0;i<256;i++) {
        char leaf[16];
        snprintf(leaf,sizeof leaf,"J%07lx.tmp",++serial&0xfffffffUL);
        if (!nc_data_file(f->path,sizeof f->path,leaf)) return 0;
        f->fd=open(f->path,O_BINARY|O_EXCL|O_CREAT|O_RDWR,0600);
        if (f->fd>=0) return 1;
        if (errno!=EEXIST) break;
    }
    return 0;
}
static void nc_dos_release(NcDosJob *j) {
    nc_dos_discard(&j->in);
    nc_dos_discard(&j->out);
    free(j->cwd); free(j->arg);
    memset(j,0,sizeof *j);
}
static int nc_dos_queue(const char *cwd,const char *arg,int tty,int script,int app) {
    if (!cwd || !*cwd || !arg || !*arg || strpbrk(arg,"\r\n")) return -1;
    /* Leave room for the /C prefix in the DOS command tail. */
    const unsigned short *page=NULL;
    char command[123];
    if (!script && !app) {
        page=nc_dos_oem();
        if (!nc_dos_tail(page,command,sizeof command,arg)) return -1;
        arg=command;
    }
    for (int slot=1;slot<18;slot++) {
        if (nc_dos_job(slot)) continue;
        NcDosJob *j=nc_dos_jobs+slot;
        j->in.fd=j->out.fd=-1;
        j->cwd=strdup(cwd); j->arg=strdup(arg); j->page=page;
        j->tty=tty; j->script=script; j->app=app;
        if (script && arg[0]=='-') {
            const char *p=arg+(arg[1]=='p'?2:1);
            j->snapshot=*p && p[strspn(p,"0123456789")]==0;
        }
        if (!j->cwd || !j->arg || (!tty && (!nc_dos_stream(&j->in) || !nc_dos_stream(&j->out)))) {
            nc_dos_release(j);
            return -1;
        }
        return slot;
    }
    return -1;
}
static int nc_dos_spawn(const char *cwd,const char *cmd,int tty,int rows,int cols) {
    (void)rows; (void)cols;
    return nc_dos_queue(cwd,cmd,tty,0,0);
}
static int nc_dos_script(const char *cwd,const char *path) {
    return nc_dos_queue(cwd,path,0,1,0);
}
static int nc_dos_application(const char *cwd,const char *path,int rows,int cols) {
    (void)rows; (void)cols;
    return nc_dos_queue(cwd,path,1,0,1);
}
static int nc_dos_size(int slot,int rows,int cols) {
    return nc_dos_job(slot) && rows>0 && cols>0 ? 0 : -1;
}
static int nc_dos_write(int slot,const char *bytes,int n) {
    NcDosJob *j=nc_dos_job(slot);
    if (!j || j->tty || j->done || j->eof || n<0) return -1;
    int rc=write(j->in.fd,bytes,n);
    if (n && rc<=0) { j->status=1; j->done=1; return -1; }
    return rc;
}
static void nc_dos_eof(int slot) {
    NcDosJob *j=nc_dos_job(slot);
    if (j) j->eof=1;
}
/* Cwd and descriptors belong to the entire DOS process. Keep scheduler
   probes outside EXEC until the parent environment has been restored. */
__attribute__((no_sanitize_coverage))
static int nc_dos_execute(NcDosJob *j,const char *exe) {
    if (j->script) return spawnl(P_WAIT,exe,exe,"--run",j->arg,(char *)NULL);
    if (j->app) return nc_dos_exec_path(j->arg,0);
    const char *shell=getenv("COMSPEC");
    if (!shell || !*shell) shell="COMMAND.COM";
    if (j->tty && !strcmp(j->arg,"COMMAND.COM")) return _dos_exec(shell,"",environ,NULL);
    char tail[128];
    snprintf(tail,sizeof tail," /C %s",j->arg);
    return _dos_exec(shell,tail,environ,NULL);
}
__attribute__((no_sanitize_coverage))
static void nc_dos_run(NcDosJob *j) {
    char prev[PATH_MAX],exe[PATH_MAX];
    int saved[3]={-1,-1,-1},active=j->tty && nc_raw;
    j->done=1; j->status=1;
    if (!getcwd(prev,sizeof prev)) return;
    if (j->script) {
        if (!__dos_argv0) return;
        _fixpath(__dos_argv0,exe);
    }
    if (chdir(dos_path(j->cwd))) return;
    fflush(NULL);
    if (active) nc_restore();
    if (!j->tty) {
        if (lseek(j->in.fd,0,SEEK_SET)<0) goto restore;
        for (int i=0;i<3;i++) {
            saved[i]=dup(i);
            if (saved[i]<0 || dup2(i ? j->out.fd : j->in.fd,i)<0 || setmode(i,O_BINARY)<0) goto restore;
        }
    }
    int rc=nc_dos_execute(j,exe);
    if (rc<0 && !j->tty) fprintf(stderr,"DOS EXEC: %s\n",strerror(errno));
    j->status=rc<0?127:rc;
restore:
    fflush(NULL);
    for (int i=0;i<3;i++) if (saved[i]>=0) {
        if (dup2(saved[i],i)<0) j->status=1;
        close(saved[i]);
    }
    if (chdir(prev)) j->status=1;
    if (active) nc_capture();
    nc_dos_discard(&j->in);
    if (!j->tty && lseek(j->out.fd,0,SEEK_SET)<0) j->status=1;
}
static int nc_dos_read(int slot,char *bytes,int n) {
    NcDosJob *j=nc_dos_job(slot);
    if (!j || n<=0) return -1;
    if (!j->done) {
        /* Large snapshots arrive over multiple NcIDE pump iterations. */
        if (j->snapshot && !j->eof) return 0;
        nc_dos_run(j);
    }
    if (j->tty) return -1;
    int got=j->page ? nc_dos_text_read(j->out.fd,j->page,bytes,n) : read(j->out.fd,bytes,n);
    if (got<0) j->status=1;
    return got>0 ? got : -1;
}
static int nc_dos_wait(int slot,int cancel) {
    NcDosJob *j=nc_dos_job(slot);
    if (!j) return 1;
    if (!j->done && !cancel) return -1;
    int status=j->done ? j->status : 130;
    nc_dos_release(j);
    return status;
}
/* No private transport for the native MIX client on DOS. */
static char *nc_dos_client_path(int tree) { (void)tree; return NULL; }
static int nc_dos_client(const char *path,int tree) { (void)path; (void)tree; return -1; }
static int nc_dos_random16(void *bytes) { return lmx_dos_random(bytes,16)==0; }
#endif
