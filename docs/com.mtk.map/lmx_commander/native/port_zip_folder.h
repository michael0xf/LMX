#ifndef NC_ZIP_FOLDER_H
#define NC_ZIP_FOLDER_H
/* The two panels and all viewers use real descriptors. Materialise a ZIP
   in a private directory, keep its originating version and publish changes
   with the same checked replacement used by the table editor. */
#include "port_data.h"
#include "port_zip_check.h"
#include <dirent.h>
#include <time.h>
#include <strings.h>

typedef struct {
    char *name;
    CmdFsStat stamp;
    int index;   /* -1 for directories implied by a path or a new item */
} NcAzItem;
typedef struct {
    NcAzItem *items;
    int count, capacity;
    mz_uint64 bytes;
} NcAzTree;
typedef struct NcAzFolder {
    char *source, *root, *parent, *virtual_path;
    CmdFsStat stamp;
    NcAzTree saved;
    struct NcAzFolder *next;
} NcAzFolder;
static NcAzFolder *nc_az_folders;
static char nc_az_problem[1024];
static int nc_az_fail(const char *text) {
    snprintf(nc_az_problem,sizeof nc_az_problem,"%s",text);
    return 0;
}
static char *nc_az_error(void) { return nc_az_problem; }
static int nc_az_zip(const char *name) {
    const char *ext=name?strrchr(name,'.'):NULL;
    return ext && !strcasecmp(ext,".zip");
}
static int nc_az_under(const char *path,const char *root) {
    size_t n=strlen(root);
    return !strncmp(path,root,n) && (!path[n] || path[n]=='/');
}
static int nc_az_safe(const char *s) {
    if (!s || !*s || strlen(s)>1023) return 0;
    unsigned depth=0;
    while (*s) {
        size_t n=strcspn(s,"/");
        if (!n || n>255 || ++depth>64 || (n==1 && *s=='.') ||
            (n==2 && s[0]=='.' && s[1]=='.')) return 0;
        for (size_t i=0;i<n;i++)
            if ((unsigned char)s[i]<32 || s[i]==127 || s[i]=='\\' || s[i]==':') return 0;
        s+=n;
        if (*s) s++;
    }
    return 1;
}
/* Parent components are opened one at a time; never follow a link supplied
   by an archive. O_EXCL also rejects duplicate or case-colliding files. */
static int nc_az_extract(NcZc *src,int root) {
    mz_uint64 total=0;
    for (int i=0;i<src->count;i++) {
        mz_zip_archive_file_stat f;
        char name[1026];
        unsigned n=mz_zip_reader_get_filename(&src->zip,i,name,sizeof name);
        if (n<2 || n>1024 || strlen(name)+1!=n || !nc_az_safe(name) ||
            !mz_zip_reader_file_stat(&src->zip,i,&f))
            return nc_az_fail("ZIP: недопустимый путь");
        unsigned type=(f.m_external_attr>>16)&0170000;
        if (f.m_is_encrypted || !f.m_is_supported || (type && type!=(f.m_is_directory?0040000:0100000)) ||
            (f.m_is_directory && f.m_uncomp_size))
            return nc_az_fail("ZIP: ссылка, шифрование или неподдерживаемый формат");
        if (f.m_uncomp_size>NC_ZC_FILE_LIMIT || (total+=f.m_uncomp_size)>NC_ZC_TOTAL_LIMIT)
            return nc_az_fail("ZIP: превышен предел распаковки");
        int dir=root;
        char *leaf=name,*slash;
        if (name[n-2]=='/') name[n-2]=0;
        while ((slash=strchr(leaf,'/'))!=NULL) {
            *slash=0;
            if (mkdirat(dir,leaf,0700) && errno!=EEXIST) break;
            int next=openat(dir,leaf,O_RDONLY|O_DIRECTORY|O_CLOEXEC|O_NOFOLLOW);
            if (next<0) break;
            if (dir!=root) close(dir);
            dir=next;
            leaf=slash+1;
        }
        int ok=0;
        if (!slash && f.m_is_directory) {
            CmdFsStat s;
            ok=(!mkdirat(dir,leaf,0700) || errno==EEXIST) &&
               !fstatat(dir,leaf,&s,AT_SYMLINK_NOFOLLOW) && S_ISDIR(s.st_mode);
        } else if (!slash) {
            int fd=openat(dir,leaf,O_WRONLY|O_CREAT|O_EXCL|O_CLOEXEC|O_NOFOLLOW,0600);
            FILE *fp=nc_tf_stream(fd,"wb");
            if (fp) {
                ok=mz_zip_reader_extract_to_cfile(&src->zip,i,fp,0) && !fflush(fp);
#if !defined(_WIN32) && !defined(MINIZ_NO_TIME)
                if (ok && f.m_time>0) {
                    struct timespec times[2]={{f.m_time,0},{f.m_time,0}};
                    futimens(fd,times);
                }
#endif
                if (fclose(fp)) ok=0;
            }
        }
        if (dir!=root) close(dir);
        if (!ok) return nc_az_fail("ZIP: ошибка записи, CRC или повтор имени");
    }
    return nc_zc_current(src) || nc_az_fail("ZIP изменён во время чтения");
}
/* Only remove the directory created and still owned by this session. */
static void nc_az_remove(int parent,const char *leaf) {
    int fd=openat(parent,leaf,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
    if (fd<0) return;
    DIR *d=fdopendir(fd);
    if (!d) { close(fd); return; }
    struct dirent *de;
    while ((de=readdir(d))!=NULL) {
        if (!strcmp(de->d_name,".") || !strcmp(de->d_name,"..")) continue;
        CmdFsStat s;
        if (!fstatat(fd,de->d_name,&s,AT_SYMLINK_NOFOLLOW) && S_ISDIR(s.st_mode))
            nc_az_remove(fd,de->d_name);
        else unlinkat(fd,de->d_name,0);
    }
    int owned=nm_named(parent,leaf,fd);
    closedir(d);
    if (owned) unlinkat(parent,leaf,AT_REMOVEDIR);
}
static int nc_az_compare(const void *a,const void *b) {
    return strcmp(((const NcAzItem*)a)->name,((const NcAzItem*)b)->name);
}
static void nc_az_clear(NcAzTree *t) {
    for (int i=0;i<t->count;i++) free(t->items[i].name);
    free(t->items);
    memset(t,0,sizeof *t);
}
static int nc_az_add(NcAzTree *t,const char *name,const CmdFsStat *s) {
    if (t->count>=10000 || !nc_az_safe(name) ||
        (!S_ISDIR(s->st_mode) && (!S_ISREG(s->st_mode) || s->st_size<0 ||
         (mz_uint64)s->st_size>NC_ZC_FILE_LIMIT || (t->bytes+=s->st_size)>NC_ZC_TOTAL_LIMIT)))
        return nc_az_fail("ZIP: слишком большой файл, ссылка или недопустимое имя");
    if (t->count==t->capacity) {
        int count=t->capacity*2+32;
        NcAzItem *a=realloc(t->items,(size_t)count*sizeof *a);
        if (!a) return nc_az_fail("Недостаточно памяти для каталога ZIP");
        t->items=a;
        t->capacity=count;
    }
    NcAzItem *e=&t->items[t->count];
    if (!(e->name=strdup(name))) return nc_az_fail("Недостаточно памяти для ZIP");
    e->stamp=*s;
    e->index=-1;
    t->count++;
    return 1;
}
static int nc_az_selected(const char *path,char **marks,int used,int *descend) {
    size_t best=0;
    int yes=!used;
    *descend=0;
    for (int i=0;i<used;i++) {
        const char *key=marks[i]+1;
        if (nc_az_under(path,key) && strlen(key)>best) {
            best=strlen(key);
            yes=marks[i][0]=='+';
        }
        if (marks[i][0]=='+' && nc_az_under(key,path)) *descend=1;
    }
    return yes;
}
static int nc_az_scan(NcAzTree *t,const char *base,char *path,size_t offset,char **marks,int used) {
    int fd=nm_directory(path);
    if (fd<0) return nc_az_fail("ZIP: не удалось прочитать папку");
    DIR *dir=fdopendir(fd);
    if (!dir) { close(fd); return nc_az_fail("ZIP: каталог недоступен"); }
    size_t len=strlen(path);
    int ok=1;
    while (ok) {
        errno=0;
        struct dirent *e=readdir(dir);
        if (!e) { ok=!errno; break; }
        if (!strcmp(e->d_name,".") || !strcmp(e->d_name,"..")) continue;
        int n=snprintf(path+len,4096-len,"%s%s",len==1?"":"/",e->d_name);
        if (n<0 || (size_t)n>=4096-len) { ok=0; break; }
        int descend;
        int selected=nc_az_selected(path,marks,used,&descend);
        if (!selected && !descend) continue;
        CmdFsStat s;
        if (fstatat(fd,e->d_name,&s,AT_SYMLINK_NOFOLLOW)) { ok=0; break; }
        if (selected || S_ISDIR(s.st_mode)) {
            ok=nc_az_add(t,path+offset,&s);
            if (ok && S_ISDIR(s.st_mode)) ok=nc_az_scan(t,base,path,offset,marks,used);
        }
    }
    path[len]=0;
    if (closedir(dir)) ok=0;
    if (!ok && !nc_az_problem[0]) nc_az_fail("ZIP: папка изменилась или недоступна");
    return ok;
}
static int nc_az_tree(NcAzTree *t,const char *base,char **marks,int used) {
    char path[4096];
    if (!base || strlen(base)>=sizeof path) return nc_az_fail("Слишком длинный путь");
    strcpy(path,base);
    if (!nc_az_scan(t,base,path,strlen(base)+(strlen(base)>1),marks,used)) return 0;
    if (t->count) qsort(t->items,t->count,sizeof *t->items,nc_az_compare);
    return 1;
}
static NcAzItem *nc_az_find(NcAzTree *tree,char *name) {
    NcAzItem key;
    key.name=name;
    return tree->count?bsearch(&key,tree->items,tree->count,sizeof key,nc_az_compare):NULL;
}
static int nc_az_same(NcAzTree *a,NcAzTree *b) {
    if (a->count!=b->count) return 0;
    for (int i=0;i<a->count;i++) if (strcmp(a->items[i].name,b->items[i].name) ||
        !nm_equal(&a->items[i].stamp,&b->items[i].stamp)) return 0;
    return 1;
}
static int nc_az_index(NcAzTree *tree,NcZc *src) {
    for (int i=0;i<src->count;i++) {
        char name[1026];
        unsigned n=mz_zip_reader_get_filename(&src->zip,i,name,sizeof name);
        if (n<2 || n>1024) return 0;
        if (name[n-2]=='/') name[n-2]=0;
        NcAzItem *a=nc_az_find(tree,name);
        if (!a || a->index>=0) return 0;
        a->index=i;
    }
    return 1;
}
static int nc_az_write_item(mz_zip_archive *writer,const char *base,NcAzItem *item) {
    char path[4096];
    CmdFsStat now;
    if (S_ISDIR(item->stamp.st_mode)) {
        if (strlen(item->name)>=1023) return 0;
        snprintf(path,sizeof path,"%s/",item->name);
        return mz_zip_writer_add_mem(writer,path,"",0,0);
    }
    if (snprintf(path,sizeof path,"%s%s%s",base,!strcmp(base,"/")?"":"/",item->name)>=(int)sizeof path) return 0;
    int fd=nc_tf_source(path);
    FILE *fp=nc_tf_stream(fd,"rb");
    if (!fp) return 0;
    MZ_TIME_T *modified=NULL;
#ifndef MINIZ_NO_TIME
    MZ_TIME_T mod=item->stamp.st_mtim.tv_sec;
    modified=&mod;
#endif
    int ok=!fstat(fd,&now) && nm_equal(&now,&item->stamp) &&
           mz_zip_writer_add_cfile(writer,item->name,fp,now.st_size,modified,NULL,0,6,NULL,0,NULL,0) &&
           !fstat(fd,&now) && nm_equal(&now,&item->stamp);
    return !fclose(fp) && ok;
}
static int nc_az_verify(NcSheetTemp *tmp,int count) {
    FILE *fp=nc_tf_stream(nc_tf_reopen(tmp),"rb");
    if (!fp) return 0;
    mz_zip_archive zip;
    memset(&zip,0,sizeof zip);
    int ok=mz_zip_reader_init_cfile(&zip,fp,(mz_uint64)tmp->sealed.st_size,0);
    if (ok) {
        ok=mz_zip_reader_get_num_files(&zip)==(mz_uint)count && mz_zip_validate_archive(&zip,0);
        if (!mz_zip_reader_end(&zip)) ok=0;
    }
    return !fclose(fp) && ok;
}
static int nc_az_write(const char *dest,const char *base,NcAzTree *tree,NcAzFolder *folder) {
    NcSheetTemp tmp;
    CmdFsStat *stamp=folder?&folder->stamp:NULL;
    int rc=nc_tf_begin(&tmp,dest,stamp);
    if (rc!=1) {
        nc_tf_release(&tmp);
        return nc_az_fail(rc==-2?(folder?"ZIP уже изменён снаружи":"Архив уже существует"):"Нельзя записать архив");
    }
    NcZc *src=folder?nc_zc_open(dest):NULL;
    FILE *fp=nc_tf_create(&tmp,stamp);
    mz_zip_archive writer;
    memset(&writer,0,sizeof writer);
    int ok=fp && (!folder || (src && nm_equal(stamp,&src->stamp))) && mz_zip_writer_init_cfile(&writer,fp,0);
    if (ok) {
        for (int i=0;ok && i<tree->count;i++) {
            NcAzItem *item=tree->items+i;
            NcAzItem *old=folder?nc_az_find(&folder->saved,item->name):NULL;
            /* A hashed or signed member should never change simply because
               another file was edited. Copy its original compressed record. */
            if (old && old->index>=0 && nm_equal(&old->stamp,&item->stamp))
                ok=mz_zip_writer_add_from_zip_reader(&writer,&src->zip,(mz_uint)old->index);
            else ok=nc_az_write_item(&writer,base,item);
            item->index=i;
        }
        if (ok) ok=mz_zip_writer_finalize_archive(&writer);
        if (!mz_zip_writer_end(&writer)) ok=0;
    }
    if (fp && fclose(fp)) ok=0;
    if (src && !nc_zc_current(src)) ok=0;
    nc_zc_free(src);
    if (ok) ok=nc_az_verify(&tmp,tree->count);
    if (ok) ok=nc_tf_commit(&tmp,dest,stamp)==1;
    nc_tf_release(&tmp);
    return ok || nc_az_fail("ZIP не сохранён. Проверьте место и исходный архив");
}
static int nc_az_pack(const char *base,const char *dest,char *single,char **marks,int used) {
    nc_az_problem[0]=0;
    char selected[4098],*one=selected;
    if (!used) {
        if (!single || !nc_az_safe(single) || strchr(single,'/') ||
            snprintf(selected,sizeof selected,"+%s%s%s",base,strlen(base)==1?"":"/",single)>=(int)sizeof selected)
            return nc_az_fail("Выберите файл или папку");
        marks=&one;
        used=1;
    }
    for (int i=0;i<used;i++) {
        if (marks[i][0]!='+') continue;
        const char *path=marks[i]+1;
        if ((!nc_az_under(path,base) && strcmp(base,"/")) || !strcmp(path,base))
            return nc_az_fail("Выделение за пределами текущей папки");
        if (nc_az_under(dest,path)) return nc_az_fail("Выберите архив вне выделенной папки");
    }
    NcAzTree tree={0};
    int ok=nc_az_tree(&tree,base,marks,used);
    if (ok && !tree.count) ok=nc_az_fail("Нет выбранных файлов");
    for (int i=0;ok && i<used;i++) if (marks[i][0]=='+' &&
        !nc_az_find(&tree,marks[i]+1+strlen(base)+(strlen(base)>1)))
        ok=nc_az_fail("Выделенный файл исчез");
    if (ok) ok=nc_az_write(dest,base,&tree,NULL);
    nc_az_clear(&tree);
    return ok;
}
/* Unpack into a new private sibling. A late CRC error or a conflicting
   destination cannot leave a partially populated extraction in the panel. */
static int nc_az_unpack(const char *path,const char *dest) {
    char name[1024],scratch[48];
    nc_az_problem[0]=0;
    NcZc *src=nc_zc_open(path);
    if (!src) return nc_az_fail(nc_zc_error());
    int parent=nc_tf_parent(dest,name);
    int ok=parent>=0 && nm_name(scratch) && !mkdirat(parent,scratch,0700);
    if (ok) {
        int fd=openat(parent,scratch,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
        ok=fd>=0 && nc_az_extract(src,fd) && nm_named(parent,scratch,fd);
        if (fd>=0) close(fd);
        if (ok) ok=!nc_rename_exclusive(parent,scratch,parent,name);
        if (!ok) nc_az_remove(parent,scratch);
    }
    if (parent>=0) close(parent);
    nc_zc_free(src);
    if (!ok && !nc_az_problem[0]) nc_az_fail("Не удалось создать папку. Выберите новое имя");
    return ok;
}
static NcAzFolder *nc_az_owner(const char *path) {
    if (path) for (NcAzFolder *d=nc_az_folders;d;d=d->next)
        if (nc_az_under(path,d->root)) return d;
    return NULL;
}
static char *nc_az_parent(const char *path) {
    NcAzFolder *d=nc_az_owner(path);
    return d && !strcmp(d->root,path)?d->parent:NULL;
}
/* Store durable locations in session documents and in the navigation trail. */
static char *nc_az_visible(char *path) {
    static char text[8192];
    NcAzFolder *d=nc_az_owner(path);
    if (!d) return path;
    int n=snprintf(text,sizeof text,"%s%s",d->virtual_path,path+strlen(d->root));
    return n>=0 && (size_t)n<sizeof text?text:path;
}
static void nc_az_release(NcAzFolder *d,int clean) {
    if (clean && d->root) {
        char leaf[1024];
        int fd=nc_tf_parent(d->root,leaf);
        if (fd>=0) { nc_az_remove(fd,leaf); close(fd); }
    }
    nc_az_clear(&d->saved);
    free(d->source); free(d->parent); free(d->root); free(d->virtual_path);
    free(d);
}
static int nc_az_sync(void) {
    /* Nested archives were opened last. Commit the inner one first. */
    for (NcAzFolder *d=nc_az_folders;d;d=d->next) {
        NcAzTree current={0};
        nc_az_problem[0]=0;
        int ok=nc_az_tree(&current,d->root,NULL,0);
        if (ok && !nc_az_same(&current,&d->saved)) {
            ok=nc_az_write(d->source,d->root,&current,d);
            if (ok) {
                nc_az_clear(&d->saved);
                d->saved=current;
                continue;
            }
        }
        nc_az_clear(&current);
        if (!ok) {
            char reason[1024];
            snprintf(reason,sizeof reason,"%s",nc_az_problem);
            snprintf(nc_az_problem,sizeof nc_az_problem,"%.230s. Рабочая копия: %.700s",reason,d->root);
            return 0;
        }
    }
    return 1;
}
static void nc_az_close(void) {
    int clean=nc_az_sync();
    while (nc_az_folders) {
        NcAzFolder *d=nc_az_folders;
        nc_az_folders=d->next;
        nc_az_release(d,clean);
    }
}
static char *nc_az_mount(char *path) {
    nc_az_problem[0]=0;
    int count=0;
    for (NcAzFolder *d=nc_az_folders;d;d=d->next) {
        if (!strcmp(d->source,path)) {
            if (nc_tf_current(&d->stamp,path)) return d->root;
            nc_az_fail("ZIP изменён снаружи. Откройте его заново после перезапуска");
            return NULL;
        }
        count++;
    }
    if (count>=32) { nc_az_fail("Закройте лишние архивы или перезапустите Commander"); return NULL; }
    NcZc *src=nc_zc_open(path);
    if (!src) { nc_az_fail(nc_zc_error()); return NULL; }
    char cache[4096],scratch[48],work[4192];
    NcAzFolder *d=calloc(1,sizeof *d);
    int parent=nc_data_open(cache,sizeof cache,1);
    int ok=d && parent>=0 && nm_name(scratch) && !mkdirat(parent,scratch,0700);
    if (ok) {
        snprintf(work,sizeof work,"%s/%s",cache,scratch);
        d->stamp=src->stamp;
        d->root=strdup(work);
        d->source=strdup(path);
        d->parent=strdup(path);
        d->virtual_path=strdup(nc_az_visible(path));
        int fd=openat(parent,scratch,O_DIRECTORY|O_RDONLY|O_CLOEXEC|O_NOFOLLOW);
        ok=d->root && d->source && d->parent && d->virtual_path && fd>=0 &&
           nc_az_extract(src,fd) && nc_az_tree(&d->saved,d->root,NULL,0) && nc_az_index(&d->saved,src);
        if (fd>=0) close(fd);
        if (!ok) nc_az_remove(parent,scratch);
    }
    if (parent>=0) close(parent);
    nc_zc_free(src);
    if (!ok) {
        if (d) nc_az_release(d,0);
        if (!nc_az_problem[0]) nc_az_fail("Не удалось развернуть ZIP в рабочей папке");
        return NULL;
    }
    char *slash=strrchr(d->parent,'/');
    slash[slash==d->parent]=0;
    d->next=nc_az_folders;
    nc_az_folders=d;
    return d->root;
}
/* Replay a saved visit, including nested archive directories, without
   treating a real directory named *.zip as a regular file. */
static char *nc_az_resolve(char *path) {
    static char resolved[8192];
    if (!path || path[0]!='/' || nc_az_owner(path) || strlen(path)>=sizeof resolved) return path;
    char work[8192];
    strcpy(work,path);
    size_t i=1;
    while (work[i]) {
        i+=strcspn(work+i,"/");
        if (i>=4 && !strncasecmp(work+i-4,".zip",4)) {
            char sep=work[i]; work[i]=0;
            CmdFsStat s;
            if (nc_tf_version(work,&s)) {
                char *root=nc_az_mount(work);
                if (!root) return NULL;
                size_t n=strlen(root),tail=sep?strlen(work+i+1)+1:0;
                if (n+tail>=sizeof work) return NULL;
                if (sep) memmove(work+n+1,work+i+1,tail);
                memcpy(work,root,n);
                i=n;
            }
            work[i]=sep;
        }
        if (work[i]) i++;
    }
    strcpy(resolved,work);
    return resolved;
}
#endif
