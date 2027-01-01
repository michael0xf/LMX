/* Explicit "lmx check": verify packaged binaries and readable working graphs.
   The file list is compiled into the launcher. */
#include <sodium/crypto_hash_sha256.h>
#ifdef KIT_NEEDS_LIBATOMIC
# include <dlfcn.h>
#endif
struct kit_file { const char *name; const char *sha256; };
#include <kit_files.h>

static void file_error(const struct kit_file *item,const char *problem) {
    fprintf(stderr,"LMX: %s: %s. For a fresh copy, extract the archive into a separate folder.\n",problem,item->name);
    exit(2);
}
static void verify_files(const char *dir) {
    const char hex[]="0123456789abcdef";
    for (const struct kit_file *item=kit_files;item->name;item++) {
        char path[CAP];
        join(path,dir,item->name);
#ifdef _WIN32
        WCHAR w[MAX_PATH];
        wide(path,w);
        for (WCHAR *p=w;*p;p++) if (*p==L'/') *p=L'\\';
        FILE *f=_wfopen(w,L"rb");
#else
        struct stat st;
        if (lstat(path,&st) || !S_ISREG(st.st_mode))
            file_error(item,"Missing file or not a regular file");
        if ((!strchr(item->name,'.') || !strcmp(item->name,"window/ld-musl-x86_64.so.1")) && access(path,X_OK))
            file_error(item,"Not executable");
        FILE *f=fopen(path,"rb");
#endif
        if (!f) file_error(item,"Missing or unreadable file");
        /* Users and the interpreter can save a new graph beside a program. */
        const char *ext=strrchr(item->name,'.');
        int graph=ext && !strcmp(ext,".lmx");
        unsigned char buffer[32768],hash[crypto_hash_sha256_BYTES];
        crypto_hash_sha256_state state;
        if (!graph) crypto_hash_sha256_init(&state);
        size_t n;
        int empty=1;
        while ((n=fread(buffer,1,sizeof buffer,f))>0) {
            empty=0;
            if (!graph) crypto_hash_sha256_update(&state,buffer,n);
        }
        int failed=ferror(f);
        if (fclose(f) || failed) file_error(item,"Cannot read file");
        if (graph) {
            if (empty) file_error(item,"Empty LMX graph");
            continue;
        }
        crypto_hash_sha256_final(&state,hash);
        for (size_t j=0;j<sizeof hash;j++)
            if (item->sha256[j*2]!=hex[hash[j]>>4] || item->sha256[j*2+1]!=hex[hash[j]&15])
                file_error(item,"Damaged or mismatched component");
    }
#ifdef KIT_NEEDS_LIBATOMIC
    void *atomic=dlopen("libatomic.so.1",RTLD_NOW|RTLD_LOCAL);
    if (!atomic) stop("System library libatomic.so.1 is missing. Install the libatomic runtime.");
    dlclose(atomic);
#endif
}
static int check_local(const char *app) {
    char path[CAP];
    verify_files(app);
    kit_data(path);
    set("LMX_CHECK_DATA",path);
    set("LMX_CHECK_KIT",app);
#ifdef KIT_WINDOW
    set("LMX_CHECK_WINDOW","1");
#else
    set("LMX_CHECK_WINDOW",NULL);
#endif
    join(path,app,"check" SEP "lmx" EXE);
    puts("OK: program files, graphs and libraries");
    fflush(stdout);
    char *args[]={path,NULL};
    return launch(args);
}
