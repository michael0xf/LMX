#ifndef NC_TABLE_FILE_H
#define NC_TABLE_FILE_H

#include "../port_local.h"

/* Only filesystem operations. The caller decides what can be saved, writes
 * and checks the data, and requests publication after the check passes. */
typedef struct {
    int parent, dir;
    char leaf[1024], scratch[48];
    CmdFsStat sealed;
} NcSheetTemp;

static int nc_tf_parent(const char *path, char leaf[1024]) {
    const char *p=path?strrchr(path,'/'):NULL;
    if (!p || !p[1] || strlen(p+1)>=1024 || !strcmp(p+1,".") ||
        !strcmp(p+1,"..") || strchr(p+1,'\\')) return -1;
    size_t len=p==path?1:(size_t)(p-path);
    char folder[4096];
    if (len>=sizeof folder) return -1;
    memcpy(folder,path,len);
    folder[len]=0;
    strcpy(leaf,p+1);
    return nm_directory(folder);
}

static int nc_tf_read(int dir,const char *leaf) {
    int fd=openat(dir,leaf,O_RDONLY|O_CLOEXEC|O_NOFOLLOW|O_NONBLOCK);
    CmdFsStat st;
    if (fd>=0 && (fstat(fd,&st) || !S_ISREG(st.st_mode))) {
        close(fd);
        return -1;
    }
    return fd;
}

static int nc_tf_source(const char *path) {
    char leaf[1024];
    int dir=nc_tf_parent(path,leaf);
    if (dir<0) return -1;
    int fd=nc_tf_read(dir,leaf);
    close(dir);
    return fd;
}

static FILE *nc_tf_stream(int fd, const char *mode) {
    if (fd<0) return NULL;
    FILE *stream=fdopen(fd,mode);
    if (!stream) close(fd);
    return stream;
}

static int nc_tf_version(const char *path, CmdFsStat *st) {
    int fd=nc_tf_source(path);
    if (fd<0) return 0;
    int ok=!fstat(fd,st);
    return !close(fd) && ok;
}

static CmdFsStat *nc_tf_capture(const char *path) {
    CmdFsStat *st=malloc(sizeof *st);
    if (st && nc_tf_version(path,st)) return st;
    free(st);
    return NULL;
}

static int nc_tf_current(const CmdFsStat *st,const char *path) {
    CmdFsStat now;
    return st && nc_tf_version(path,&now) && nm_equal(st,&now);
}

static int nc_tf_same(const char *a,const char *b) {
    CmdFsStat x,y;
    return a && b && *a && *b && (!strcmp(a,b) ||
           (nc_tf_version(a,&x) && nc_tf_version(b,&y) && nm_identity(&x,&y)));
}

static void nc_tf_release(NcSheetTemp *t) {
    if (t->dir>=0) {
        unlinkat(t->dir,"sheet",0);
        if (nm_named(t->parent,t->scratch,t->dir))
            unlinkat(t->parent,t->scratch,AT_REMOVEDIR);
        close(t->dir);
    }
    if (t->parent>=0) close(t->parent);
}

/* Keep intermediate files in a private sibling directory. Both writers
 * receive a stream opened by the owner, never the destination pathname. */
static int nc_tf_begin(NcSheetTemp *t,const char *path,const CmdFsStat *st) {
    t->dir=-1;
    t->parent=nc_tf_parent(path,t->leaf);
    if (t->parent<0) return 0;
    CmdFsStat now;
    int exists=!fstatat(t->parent,t->leaf,&now,AT_SYMLINK_NOFOLLOW);
    if (st) {
        if (!exists || !nm_equal(&now,st)) return -2;
        if (!(st->st_mode&0222)) return 0;
    } else {
        if (exists) return -2;
        if (errno!=ENOENT) return 0;
    }
    if (!nm_name(t->scratch) || mkdirat(t->parent,t->scratch,0700)) return 0;
    t->dir=openat(t->parent,t->scratch,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
    if (t->dir<0) {
        unlinkat(t->parent,t->scratch,AT_REMOVEDIR);
        return 0;
    }
    return 1;
}

static FILE *nc_tf_create(NcSheetTemp *t,const CmdFsStat *st) {
    int fd=openat(t->dir,"sheet",O_WRONLY|O_CREAT|O_EXCL|O_NOFOLLOW|O_CLOEXEC,0600);
    if (fd<0) return NULL;
    if (st && fchmod(fd,st->st_mode&0777)) {
        close(fd);
        return NULL;
    }
    return nc_tf_stream(fd,"wb");
}

/* Capture the identity of the closed file being re-read. */
static int nc_tf_reopen(NcSheetTemp *t) {
    int fd=nc_tf_read(t->dir,"sheet");
    if (fd<0) return -1;
    if (fstat(fd,&t->sealed)) {
        close(fd);
        return -1;
    }
    return fd;
}

static int nc_tf_commit(NcSheetTemp *t,const char *path,CmdFsStat *st) {
    CmdFsStat now;
    int fd=openat(t->dir,"sheet",O_WRONLY|O_CLOEXEC|O_NOFOLLOW);
    if (fd<0) return 0;
    int ok=!fstat(fd,&now) && nm_equal(&now,&t->sealed) && !fsync(fd);
    if (close(fd) || !ok) return 0;
    char leaf[1024];
    int parent=nc_tf_parent(path,leaf);
    if (parent<0) return -2;
    CmdFsStat x,y;
    ok=!fstat(parent,&x) && !fstat(t->parent,&y) && nm_identity(&x,&y);
    close(parent);
    if (!ok || strcmp(leaf,t->leaf)) return -2;
    if (fstatat(t->dir,"sheet",&now,AT_SYMLINK_NOFOLLOW) || !nm_equal(&now,&t->sealed)) return 0;
    if (st) {
        if (fstatat(t->parent,t->leaf,&now,AT_SYMLINK_NOFOLLOW) || !nm_equal(st,&now)) return -2;
        if (renameat(t->dir,"sheet",t->parent,t->leaf)) return 0;
        if (fstatat(t->parent,t->leaf,&now,AT_SYMLINK_NOFOLLOW) ||
            !nm_identity(&t->sealed,&now) || t->sealed.st_size!=now.st_size) return -2;
        *st=now;
    } else if (nc_rename_exclusive(t->dir,"sheet",t->parent,t->leaf)) {
        return errno==EEXIST?-2:0;
    }
    return 1;
}
#endif
