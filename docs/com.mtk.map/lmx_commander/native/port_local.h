#ifndef NC_LOCAL_H
#define NC_LOCAL_H

/* Shared descriptor operations for the local filesystem. A Commander path
 * must traverse real directories. A version includes both change times. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <errno.h>
#include <fcntl.h>
#ifdef _WIN32
#include <port_files.h>
#else
#include <unistd.h>
#include "port_operations.h"
#endif

static const char nm_digits[]="0123456789abcdef";
static void nm_hex(char *hex,const unsigned char *data,int n) {
    for (int i=0;i<n;++i) {
        hex[2*i]=nm_digits[data[i]>>4];
        hex[2*i+1]=nm_digits[data[i]&15];
    }
    hex[2*n]=0;
}
static int nm_name(char out[48]) {
    unsigned char data[16];
#ifdef _WIN32
    typedef BOOLEAN (WINAPI *Random)(void *,ULONG);
    HMODULE dll=LoadLibraryW(L"advapi32.dll");
    if (!dll) return 0;
    Random fill=(Random)GetProcAddress(dll,"SystemFunction036");
    int ok=fill && fill(data,sizeof data);
    FreeLibrary(dll);
    if (!ok) return 0;
#else
    int fd=open("/dev/urandom",O_RDONLY|O_CLOEXEC);
    if (fd<0) return 0;
    ssize_t n=read(fd,data,sizeof data);
    close(fd);
    if (n!=(ssize_t)sizeof data) return 0;
#endif
    strcpy(out,".lmx-part-");
    nm_hex(out+10,data,sizeof data);
    return 1;
}
static int nm_directory(const char *path) {
    const int flags=O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC;
    if (!path || *path!='/') return -1;
#ifdef _WIN32
    /* nc_walk in port_files opens each component relative to its parent. */
    int fd=openat(AT_FDCWD,path,flags);
    return fd==NC_DRIVES?-1:fd;
#else
    int fd=open("/",flags);
    const char *p=path+1;
    while (fd>=0 && *p) {
        char name[256];
        size_t n=strcspn(p,"/");
        if (!n || n>=sizeof name) { close(fd); return -1; }
        memcpy(name,p,n);
        name[n]=0;
        if (!strcmp(name,".") || !strcmp(name,"..")) { close(fd); return -1; }
        int child=openat(fd,name,flags);
        close(fd);
        fd=child;
        p+=n+(p[n]=='/');
    }
    return fd;
#endif
}
static int nm_identity(const CmdFsStat *a,const CmdFsStat *b) {
    return a->st_dev==b->st_dev && a->st_ino==b->st_ino;
}
static int nm_equal(const CmdFsStat *a,const CmdFsStat *b) {
    return nm_identity(a,b) && a->st_size==b->st_size &&
           a->st_mtim.tv_sec==b->st_mtim.tv_sec && a->st_mtim.tv_nsec==b->st_mtim.tv_nsec &&
           a->st_ctim.tv_sec==b->st_ctim.tv_sec && a->st_ctim.tv_nsec==b->st_ctim.tv_nsec;
}
static int nm_named(int dir,const char *name,int fd) {
    CmdFsStat opened,named;
    return !fstat(fd,&opened) && !fstatat(dir,name,&named,AT_SYMLINK_NOFOLLOW) &&
           nm_identity(&opened,&named);
}
#endif
