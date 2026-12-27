
typedef struct { struct dirent **list; int n,pos,fd; } MixaDir;
typedef int MixaFio;
int mixa_dir_list_open(MixaDir **d, const char *p) {
    *d=calloc(1,sizeof(MixaDir));
    if (!*d) return MIXA_DIR_ERR_NOMEM;
    (*d)->fd=open(p,O_DIRECTORY|O_RDONLY|O_NOFOLLOW);
    if ((*d)->fd>=0) {
        (*d)->n=scandir(p,&(*d)->list,NULL,alphasort);
        if ((*d)->n>=0) return 0;
        close((*d)->fd);
    }
    free(*d);return MIXA_DIR_ERR_IO;
}
void mixa_dir_list_close(MixaDir *d) {
    for (int i=0;i<d->n;i++) free(d->list[i]);
    free(d->list); close(d->fd); free(d);
}
int mixa_stat_at(int dir, const char *p, MixaDirEntry *out) {
    struct stat st;
    if (fstatat(dir,p,&st,AT_SYMLINK_NOFOLLOW))
        return errno==ENOENT ? MIXA_DIR_ERR_MISSING : MIXA_DIR_ERR_IO;
    if (!S_ISDIR(st.st_mode) && !S_ISREG(st.st_mode)) return MIXA_DIR_ERR_IO;
    out->is_dir = S_ISDIR(st.st_mode);
    return 0;
}
int mixa_dir_stat(const char *p,MixaDirEntry *out) { return mixa_stat_at(AT_FDCWD,p,out); }
int mixa_dir_list_next(MixaDir *d, MixaDirEntry *out) {
    for (;;) {
        if(d->pos==d->n) return MIXA_DIR_END;
        struct dirent *e=d->list[d->pos++];
        if (!strcmp(e->d_name,".") || !strcmp(e->d_name,"..")) continue;
        if (strlen(e->d_name)>=sizeof out->name || strchr(e->d_name,92)) return MIXA_DIR_ERR_IO;
        strcpy(out->name,e->d_name);
        return mixa_stat_at(d->fd,out->name,out);
    }
}
int mixa_dir_entry_is_dir(const MixaDirEntry *e) { return e->is_dir; }
const char *mixa_dir_entry_name(const MixaDirEntry *e) { return e->name; }
int mixa_dir_mkdir(const char *p) { return mkdir(p,0700) ? MIXA_DIR_ERR_IO : 0; }
int mixa_dir_remove(const char *p) { return unlink(p); }
int fio(int **out, const char *p, int flags) {
    int *fd=malloc(sizeof *fd);
    if(!fd) return MIXA_FIO_ERR_NOMEM;
    *fd=open(p,flags|O_NOFOLLOW,0600);
    if(*fd>=0){*out=fd;return 0;}
    int err=errno;
    free(fd);
    return err==EEXIST?MIXA_FIO_ERR_EXISTS:err==ENOENT?MIXA_FIO_ERR_MISSING:MIXA_FIO_ERR_IO;
}
int mixa_fio_open_read(int **out,const char *p) {return fio(out,p,O_RDONLY);}
int mixa_fio_open_write_new(int **out,const char *p){return fio(out,p,O_WRONLY|O_CREAT|O_EXCL);}
void mixa_fio_close(int *fd){close(*fd);free(fd);}
int mixa_fio_read(int *fd,void *buf,size_t cap,size_t *n,const MixaFioFaultVTable *f,size_t done){
    if(f && f->on_read && f->on_read(f->ctx,done)) return MIXA_FIO_ERR_IO;
    ssize_t r=read(*fd,buf,cap);
    if(r<0) return MIXA_FIO_ERR_IO;
    *n=r;return 0;
}
int mixa_fio_write(int *fd,const void *buf,size_t len,const MixaFioFaultVTable *f,size_t done){
    if(f && f->on_write && f->on_write(f->ctx,done)) return MIXA_FIO_ERR_IO;
    return write(*fd,buf,len)==(ssize_t)len?0:MIXA_FIO_ERR_IO;
}
