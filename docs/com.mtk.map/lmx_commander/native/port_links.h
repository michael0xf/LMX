#ifndef NC_PORT_LINKS_H
#define NC_PORT_LINKS_H
/* ClearShell's app/<label>.link directory. The payload is one LMX field,
   never an executable path or shell fragment. Bind to the local catalogue
   again on activation. All filesystem operations use the panel's port. */
#include <errno.h>
#include <fcntl.h>
#include <unistd.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <port_operations.h>
#ifdef _WIN32
#include <port_files.h>
#endif

typedef struct { int app,known; char path[8192]; } NcLinks;
static int nc_link_path(char *out) {
#ifdef _WIN32
    WCHAR profile[8192];
    char home[8192];
    DWORD n=GetEnvironmentVariableW(L"USERPROFILE",profile,8192);
    if (!n || n>=8192 || !WideCharToMultiByte(CP_UTF8,0,profile,-1,home,sizeof home,NULL,NULL)) return 0;
#else
    const char *home=getenv("HOME");
    if (!home || *home!='/') return 0;
#endif
    char *base=realpath(home,NULL);
    if (!base) return 0;
    int len=snprintf(out,8192,"%s%s.lmx/app",base,base[strlen(base)-1]=='/'?"":"/");
    free(base);
    return len>0 && len<8192;
}
static int nc_link_here(const char *base) {
    char path[8192];
    if (!base || !nc_link_path(path)) return 0;
    size_t n=strlen(path);
    return !strncmp(base,path,n) && (!base[n] || base[n]=='/');
}
static int nc_link_child(int parent,const char *name) {
    if (parent<0 || (mkdirat(parent,name,0700)<0 && errno!=EEXIST)) return -1;
    return openat(parent,name,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
}
static int nc_profile_open(char *path,int create) {
    if (!nc_link_path(path)) return -1;
    char *end=path+strlen(path)-sizeof(".lmx/app")+1;
    *end=0;
    int home=open(path,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
    *end='.';
    if (home<0) return -1;
    int root=create?nc_link_child(home,".lmx"):openat(home,".lmx",O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
    close(home);
    return root;
}
static int nc_link_directory(NcLinks *links) {
    int root=nc_profile_open(links->path,1);
    if (root<0) return 0;
    links->app=nc_link_child(root,"app");
    links->known=nc_link_child(root,".imported");
    close(root);
    if (links->app<0 || links->known<0) {
        if (links->app>=0) close(links->app);
        if (links->known>=0) close(links->known);
        return 0;
    }
    return 1;
}

static int nc_link_bytes(int dir,const char *name,char *buf,int cap) {
    if (!name || !*name || strchr(name,'/')) return 0;
    int fd=openat(dir,name,O_RDONLY|O_NONBLOCK|O_CLOEXEC|O_NOFOLLOW);
    if (fd<0) return 0;
    CmdFsStat info;
    int size=0;
    if (!fstat(fd,&info) && S_ISREG(info.st_mode) && info.st_size>0 && info.st_size<cap) {
        size=(int)info.st_size;
        if (read(fd,buf,size)!=size || memchr(buf,0,size)) size=0;
    }
    close(fd);
    buf[size]=0;
    return size;
}
static int nc_link_suffix(const char *name) {
    size_t n=name?strlen(name):0;
    return n>5 && !strcmp(name+n-5,".link");
}
/* Limit parsing to one quoted string, even for a link copied from another
   machine. Unsupported syntax stays an ordinary viewable text file. */
static int nc_link_read(const char *base,const char *name,char *kind,char *id) {
    if (!nc_link_suffix(name)) return 0;
    int dir=open(base,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
    if (dir<0) return 0;
    char body[16416];
    int n=nc_link_bytes(dir,name,body,sizeof body);
    close(dir);
    if (!n) return 0;
    const char *p=body;
    if (!strncmp(p,"application:",12)) strcpy(kind,"application");
    else if (!strncmp(p,"desktop:",8)) strcpy(kind,"desktop");
    else return 0;
    p+=strlen(kind)+1;
    p+=strspn(p," \t");
    if (*p++!='"') return 0;
    int i=0;
    while (*p && *p!='"') {
        if (*p=='\\') {
            ++p;
            if (*p!='\\' && *p!='"') return 0;
        }
        if ((unsigned char)*p<32 || i>=8191) return 0;
        id[i++]=*p++;
    }
    id[i]=0;
    if (!i || *p++!='"') return 0;
    return p[strspn(p," \t\r\n")]==0;
}
/* A copy of the small source descriptor is remembered outside app/.
   Moving, copying, renaming or deleting a shortcut must never cause it
   to reappear on the next visit. A newly installed app is still imported. */
static int nc_link_create(int dir,const char *file,const char *body,int len) {
    int fd=openat(dir,file,O_WRONLY|O_CLOEXEC|O_NOFOLLOW|O_CREAT|O_EXCL,0600);
    if (fd<0) {
        if (errno!=EEXIST) return -1;
        char previous[16416];
        return nc_link_bytes(dir,file,previous,sizeof previous)==len && !memcmp(body,previous,len);
    }
    int ok=write(fd,body,len)==len;
    if (close(fd)<0 || !ok) {unlinkat(dir,file,0); return -1;}
    return 1;
}
static size_t nc_link_label(char *out,const char *label) {
    size_t n=0;
    for (; *label && n<212; ++label)
        out[n++]=((unsigned char)*label<32 || strchr("/\\:*?\"<>|",*label))?'_':*label;
    while (n && ((unsigned char)*label&192)==128) {--n; --label;}
    while (n && (out[n-1]==' ' || out[n-1]=='.')) --n;
    out[n]=0;
    return n;
}
/* Two independent sources can both be named "applications". Keep their
   assignments stable, including when one of the directories disappears. */
static int nc_link_group(NcLinks *links,const char *path) {
    const char *leaf=strrchr(path,'/');
    if (!leaf || leaf==path) return -1;
    char source[8192],folder[256],record[256];
    size_t len=(size_t)(leaf-path);
    memcpy(source,path,len);
    source[len]=0;
    const char *base=strrchr(source,'/');
    size_t n=nc_link_label(folder,base?base+1:source);
    if (!n) return -1;
    for (int i=1;i<=256;i++) {
        if (i>1) snprintf(folder+n,sizeof folder-n," (%d)",i);
        snprintf(record,sizeof record,"group-%.230s",folder);
        int result=nc_link_create(links->known,record,source,(int)len);
        if (result<0) return -1;
        if (result) return nc_link_child(links->app,folder);
    }
    return -1;
}
static void nc_link_write(NcLinks *links,const char *label,const char *kind,const char *id) {
    if (!label || !id || !*id || strlen(id)>=8192) return;
    char file[256],body[16416],previous[16416],record[64];
    size_t n=nc_link_label(file,label);
    if (!n) return;
    int len=snprintf(body,sizeof body,"%s: \"",kind);
    int external=!strcmp(kind,"desktop");
    const char *path=id;
    for (;*id;id++) {
        if ((unsigned char)*id<32) return;
        if (*id=='\\' || *id=='"') body[len++]='\\';
        body[len++]=*id;
    }
    body[len++]='"'; body[len++]='\n'; body[len]=0;
    unsigned long long hash=14695981039346656037ULL;
    for (int j=0;j<len;j++) hash=(hash^(unsigned char)body[j])*1099511628211ULL;
    snprintf(record,sizeof record,"%016llx.lmx",hash);
    int size=nc_link_bytes(links->known,record,previous,sizeof previous);
    if (size==len && !memcmp(body,previous,len)) return;
    int dir=external?nc_link_group(links,path):links->app;
    if (dir<0) return;
    for (int i=1;i<=256;i++) {
        if (i==1) strcpy(file+n,".link");
        else snprintf(file+n,sizeof file-n," (%d).link",i);
        int result=nc_link_create(dir,file,body,len);
        if (result<0) break;
        if (result) {
            nc_link_create(links->known,record,body,len);
            break;
        }
    }
    if (external) close(dir);
}
#endif
