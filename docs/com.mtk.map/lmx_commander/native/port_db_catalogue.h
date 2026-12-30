#ifndef NC_DB_CATALOGUE_H
#define NC_DB_CATALOGUE_H
#include <port_links.h>
#include <sodium/core.h>
#include <sodium/crypto_generichash_blake2b.h>
#ifndef _WIN32
#include <port_sessions.h>
#endif

/* Keep the shipped catalogue covered by the kit's integrity check. The
 * first visit installs a working copy for this user and this build. An
 * update never replaces their edits, even across concurrent instances. */
/* The Windows file port accepts absolute paths for directories and
 * opens regular files by leaf name relative to a directory descriptor. */
static int nc_db_parent(const char *path,const char **leaf) {
    char folder[8192];
    const char *slash=strrchr(path,'/');
    if (!slash || slash-path>=(int)sizeof folder || !slash[1]) return -1;
    size_t length=slash==path?1:(size_t)(slash-path);
    memcpy(folder,path,length);
    folder[length]=0;
    *leaf=slash+1;
    return open(folder,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
}
static int nc_db_regular(const char *path) {
    const char *leaf;
    CmdFsStat info;
    int dir=nc_db_parent(path,&leaf);
    if (dir<0) return 0;
    int ok=!fstatat(dir,leaf,&info,AT_SYMLINK_NOFOLLOW) && S_ISREG(info.st_mode);
    close(dir);
    return ok;
}
static int nc_db_profile_file(char *out,const char *name) {
    if (!nc_link_path(out)) return 0;
    char *tail=strrchr(out,'/');
    if (!tail || (size_t)(tail-out)+strlen(name)+2>4096) return 0;
    strcpy(tail+1,name);
    return 1;
}
static char *nc_db_install_catalogue(const char *source,int slot,char *out) {
    char name[96],tmp[96],home[8192];
    unsigned char digest[16];
    CmdFsStat st;
    const char *leaf;
    int dir=nc_db_parent(source,&leaf);
    if (dir<0) return NULL;
    int fd=openat(dir,leaf,O_RDONLY|O_CLOEXEC|O_NOFOLLOW|O_NONBLOCK);
    close(dir);
    if (fd<0) return NULL;
    unsigned char *bytes=NULL;
    int n=0,ok=0;
    if (!fstat(fd,&st) && S_ISREG(st.st_mode) && st.st_size>=100 &&
        st.st_size<=128*1024*1024 && (bytes=malloc((size_t)st.st_size))) {
        n=(int)st.st_size;
        int pos=0;
        while (pos<n) {
            int got=(int)read(fd,bytes+pos,(unsigned)(n-pos));
            if (got<0 && errno==EINTR) continue;
            if (got<=0) break;
            pos+=got;
        }
        ok=pos==n && !memcmp(bytes,"SQLite format 3",16) && sodium_init()>=0 &&
            !crypto_generichash_blake2b(digest,sizeof digest,bytes,(unsigned)n,NULL,0);
    }
    close(fd);
    if (!ok) { free(bytes); return NULL; }
    int at=snprintf(name,sizeof name,"kernel-%s-",slot?"terminal":"window");
    for (int i=0;i<16;i++) snprintf(name+at+2*i,3,"%02x",(unsigned)digest[i]);
    strcat(name,".sqlite3");
    if (!nc_db_profile_file(out,name)) { free(bytes); return NULL; }
    int root=nc_profile_open(home,1);
    if (root<0) { free(bytes); return NULL; }
    if (fstatat(root,name,&st,AT_SYMLINK_NOFOLLOW)<0 && errno==ENOENT) {
        for (int i=0;i<32;i++) {
            snprintf(tmp,sizeof tmp,".catalogue-%lu-%d.tmp",(unsigned long)getpid(),i);
            fd=openat(root,tmp,O_WRONLY|O_CREAT|O_EXCL|O_CLOEXEC|O_NOFOLLOW,0600);
            if (fd<0 && errno==EEXIST) continue;
            if (fd>=0) {
                ok=write(fd,bytes,(unsigned)n)==n && !fsync(fd);
                if (close(fd)) ok=0;
                if (!ok || nc_rename_exclusive(root,tmp,root,name)) unlinkat(root,tmp,0);
            }
            break;
        }
    }
    free(bytes);
    ok=!fstatat(root,name,&st,AT_SYMLINK_NOFOLLOW) && S_ISREG(st.st_mode);
    close(root);
    return ok?out:NULL;
}
static char *nc_db_catalogue(int slot) {
    static char result[8192];
    if (slot==3)
        return nc_db_profile_file(result,"rights.sqlite3") && nc_db_regular(result)?result:NULL;
    char path[8192];
#ifdef _WIN32
    WCHAR name[8192];
    DWORD n=GetModuleFileNameW(NULL,name,8192);
    if (!n || n>=8192 || !WideCharToMultiByte(CP_UTF8,0,name,-1,path,sizeof path,NULL,NULL)) return NULL;
    char *binary=realpath(path,NULL);
#else
    const char *exe=nc_session_executable();
    char *binary=exe?realpath(exe,NULL):NULL;
#endif
    if (!binary) return NULL;
    int size=snprintf(path,sizeof path,"%s",binary);
    free(binary);
    if (size<0 || size>4000) return NULL;
    char *tail=strrchr(path,'/');
    if (!tail) return NULL;
    *tail=0;
    char *part=strrchr(path,'/');
    if (part && (!strcmp(part,"/window") || !strcmp(part,"/terminal"))) {
        if (slot!=0 && slot!=1) return NULL;
        strcpy(part,slot?"/terminal/lmx.sqlite":"/window/lmx.sqlite");
        return nc_db_install_catalogue(path,slot,result);
    }
    if (slot!=2) return NULL;
    const char *sources[]={"/lmx.sqlite","/lmx_commander.sqlite","/build.sqlite",NULL};
    for (int i=0;sources[i];i++) {
        strcpy(tail,sources[i]);
        if (nc_db_regular(path)) { strcpy(result,path); return result; }
    }
    return NULL;
}
#endif
