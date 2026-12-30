#ifndef LMX_COMMANDER_DB_DEMO_H
#define LMX_COMMANDER_DB_DEMO_H
#include <port_links.h>
#include <sqlite3.h>
#include <limits.h>

/* Work inside the same private directory as lastState.lmx. The name of
 * an existing database wins, including after another Commander starts. */
static int nc_db_demo_path(char *path) {
    int root=nc_profile_open(path,1);
    if (root<0) return -1;
    char *name=strrchr(path,'/');
    if (!name || (name-path)+sizeof "/demo.sqlite3">4096) {
        close(root);
        return -1;
    }
    strcpy(name,"/demo.sqlite3");
    CmdFsStat info;
    int found=fstatat(root,"demo.sqlite3",&info,AT_SYMLINK_NOFOLLOW);
    int result=found<0 ? (errno==ENOENT?0:-1) : (S_ISREG(info.st_mode)?1:-1);
    close(root);
    return result;
}

/* Finish the example in memory before making it visible. Never run seed
 * statements against a pre-existing database, even if it has no tables. */
static int nc_db_demo_publish(sqlite3 *db) {
    sqlite3_int64 length=0;
    unsigned char *bytes=sqlite3_serialize(db,"main",&length,0);
    char path[8192],tmp[96];
    int result=0;
    if (bytes && length>0 && length<=INT_MAX) {
        int root=nc_profile_open(path,0);
        if (root>=0) {
            int fd=-1;
            for (int i=0;i<32;i++) {
                snprintf(tmp,sizeof tmp,".demo-%lu-%d.tmp",(unsigned long)getpid(),i);
                fd=openat(root,tmp,O_CREAT|O_EXCL|O_WRONLY|O_NOFOLLOW|O_CLOEXEC,0600);
                if (fd>=0 || errno!=EEXIST) break;
            }
            if (fd>=0) {
                int ok=write(fd,bytes,(unsigned)length)==length && fsync(fd)==0;
                if (close(fd)<0) ok=0;
                if (ok && nc_rename_exclusive(root,tmp,root,"demo.sqlite3")==0) result=1;
                else {
                    unlinkat(root,tmp,0);
                    result=nc_db_demo_path(path)==1;
                }
            }
            close(root);
        }
    }
    sqlite3_free(bytes);
    return result;
}

/* Preview a real SQLite file under the cursor, never a shortcut or text
 * file merely because it was selected when the navigator was opened. */
static int nc_db_selected(const char *dir,const char *file) {
    int root=open(dir,O_RDONLY|O_DIRECTORY|O_CLOEXEC|O_NOFOLLOW);
    if (root<0) return 0;
    CmdFsStat info;
    int ok=!fstatat(root,file,&info,AT_SYMLINK_NOFOLLOW) && S_ISREG(info.st_mode) && info.st_size>=100;
    close(root);
    if (!ok) return 0;
    char path[8192],head[16];
    int n=snprintf(path,sizeof path,"%s/%s",dir,file);
    if (n<=0 || n>=(int)sizeof path) return 0;
    const char *name=path;
#ifdef _WIN32
    if (name[0]=='/' && name[1] && name[2]==':') name++;
#endif
    /* Let SQLite own file handles. A plain close() here can release an
     * active transaction's POSIX locks in another panel on the same file. */
    sqlite3 *db=NULL;
    sqlite3_file *handle=NULL;
    int result=sqlite3_open_v2(name,&db,SQLITE_OPEN_READONLY|SQLITE_OPEN_NOFOLLOW,NULL)==SQLITE_OK
        && sqlite3_file_control(db,"main",SQLITE_FCNTL_FILE_POINTER,&handle)==SQLITE_OK
        && handle && handle->pMethods && handle->pMethods->xRead(handle,head,sizeof head,0)==SQLITE_OK
        && !memcmp(head,"SQLite format 3",16);
    sqlite3_close(db);
    return result;
}
/* Use the same home as the SSH port, without opening its store for
 * creation just to populate the list of existing databases. */
static char *nc_db_ssh_path(void) {
    char home[8192];
    static char path[4096];
    if (!nc_link_path(home)) return NULL;
    home[strlen(home)-sizeof("/.lmx/app")+1]=0;
    if (!*home) strcpy(home,"/");
    int n=snprintf(path,sizeof path,"%s%s.lmx-ssh.sqlite3",home,home[strlen(home)-1]=='/'?"":"/");
    return n>0 && n<(int)sizeof path && nc_db_selected(home,".lmx-ssh.sqlite3") ? path : NULL;
}
#endif
