#ifndef NC_FILE_ITEM_H
#define NC_FILE_ITEM_H
/* FileAdapter / FileItem in ClearShell keep a description for the current
   item. Cache it with the directory snapshot, independent of the renderer. */
#include <stdio.h>
#include <string.h>
#include <time.h>
#include <dirent.h>
#ifdef _WIN32
#include <port_files.h>
#else
#include <pwd.h>
#include <grp.h>
#include <sys/stat.h>
#endif

typedef struct {
    char total[96], detail[256], short_detail[96];
    int current;
} NcFileCard;

static void nc_item_number(char *s, unsigned long long value) {
    char raw[32];
    int n=snprintf(raw,sizeof raw,"%llu",value);
    for (int i=0;i<n;i++) {
        if (i && (n-i)%3==0) *s++=' ';
        *s++=raw[i];
    }
    *s=0;
}

static int nc_item_stat(const char *path, unsigned long long *size, NcFileCard *card) {
    int folder;
    char stamp[32]="", owner[144]="", kind[56]="Folder";
#ifdef _WIN32
    WCHAR *name=nc_normal(path);
    WIN32_FILE_ATTRIBUTE_DATA data;
    int ok=name && *name && GetFileAttributesExW(name,GetFileExInfoStandard,&data);
    free(name);
    if (!ok) return -1;
    folder=(data.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY)!=0;
    *size=((unsigned long long)data.nFileSizeHigh<<32) | data.nFileSizeLow;
    if (card) {
        FILETIME local;
        SYSTEMTIME t;
        if (FileTimeToLocalFileTime(&data.ftLastWriteTime,&local) &&
                FileTimeToSystemTime(&local,&t))
            snprintf(stamp,sizeof stamp,"%02u-%02u-%02u %02u:%02u",
                     t.wDay,t.wMonth,t.wYear%100,t.wHour,t.wMinute);
    }
#else
    struct stat st;
    if (lstat(path,&st)!=0) return -1;
    folder=S_ISDIR(st.st_mode);
    *size=st.st_size<0 ? 0 : (unsigned long long)st.st_size;
    if (card) {
        struct tm local;
        struct passwd user,*pw;
        struct group group,*gr;
        char u[4096],g[4096],uid[32],gid[32];
        snprintf(uid,sizeof uid,"%lu",(unsigned long)st.st_uid);
        snprintf(gid,sizeof gid,"%lu",(unsigned long)st.st_gid);
        if (getpwuid_r(st.st_uid,&user,u,sizeof u,&pw)) pw=NULL;
        if (getgrgid_r(st.st_gid,&group,g,sizeof g,&gr)) gr=NULL;
        snprintf(owner,sizeof owner,"%s %s  ",pw ? pw->pw_name : uid,gr ? gr->gr_name : gid);
        if (localtime_r(&st.st_mtime,&local))
            strftime(stamp,sizeof stamp,"%d-%m-%y %H:%M",&local);
    }
#endif
    if (card) {
        if (!folder) {
            char number[32];
            nc_item_number(number,*size);
            snprintf(kind,sizeof kind,"%s B",number);
#ifndef _WIN32
            if (S_ISLNK(st.st_mode)) strcpy(kind,"Link");
#endif
        }
        snprintf(card->short_detail,sizeof card->short_detail,"%s  %s",kind,stamp);
        snprintf(card->detail,sizeof card->detail,"%s%s",owner,card->short_detail);
    }
    return folder;
}

/* Count this level only, once. Never recurse or add directory sizes. */
static NcFileCard *nc_item_card(const char *dir,void *items,int count) {
    struct dirent **entries=items;
    NcFileCard *card=calloc(1,sizeof *card);
    if (!card) return NULL;
    card->current=-1;
    unsigned long long bytes=0;
    char path[8192],number[32];
    int files=0, incomplete=0;
    for (int i=0;i<count;i++) {
        const struct dirent *entry=entries[i];
        if (entry->d_type==DT_DIR || !strcmp(entry->d_name,"..")) continue;
        int n=snprintf(path,sizeof path,"%s%s%s",dir,dir[strlen(dir)-1]=='/'?"":"/",entry->d_name);
        unsigned long long size;
        int kind=n<0 || (size_t)n>=sizeof path ? -1 : nc_item_stat(path,&size,NULL);
        if (kind<0) incomplete=1;
        if (kind==0) {bytes+=size; files++;}
    }
    nc_item_number(number,bytes);
    snprintf(card->total,sizeof card->total,"%s%s bytes in %d file%s",
             incomplete ? "≥ " : "",number,files,files==1?"":"s");
    return card;
}
static void nc_item_select(NcFileCard *card, const char *path, int focus) {
    if (!card || focus==card->current) return;
    card->current=focus;
    card->detail[0]=card->short_detail[0]=0;
    unsigned long long size;
    if (focus>=0) nc_item_stat(path,&size,card);
}
#endif
