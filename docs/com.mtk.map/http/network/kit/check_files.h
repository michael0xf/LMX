/* Check the exact files placed next to this launcher before starting LMX.
   The hash list is compiled into the launcher. Nothing is read from PATH,
   the caller's working directory, or a live profile. */
#include <sodium/crypto_hash_sha256.h>
#ifdef KIT_NEEDS_LIBATOMIC
# include <dlfcn.h>
#endif
struct kit_file { const char *name; const char *sha256; };
#include <kit_files.h>

static void file_error(const struct kit_file *item,const char *problem) {
    fprintf(stderr,"Mix: %s: %s. Extract the whole archive again.\n",problem,item->name);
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
        if (!strchr(item->name,'.') && access(path,X_OK))
            file_error(item,"Not executable");
        FILE *f=fopen(path,"rb");
#endif
        if (!f) file_error(item,"Missing or unreadable file");
        unsigned char buffer[32768],hash[crypto_hash_sha256_BYTES];
        crypto_hash_sha256_state state;
        crypto_hash_sha256_init(&state);
        size_t n;
        while ((n=fread(buffer,1,sizeof buffer,f))>0)
            crypto_hash_sha256_update(&state,buffer,n);
        if (ferror(f) || fclose(f)) file_error(item,"Cannot read file");
        crypto_hash_sha256_final(&state,hash);
        for (size_t j=0;j<sizeof hash;j++)
            if (item->sha256[j*2]!=hex[hash[j]>>4] || item->sha256[j*2+1]!=hex[hash[j]&15])
                file_error(item,strstr(item->name,".lmx") ? "Damaged or mismatched LMX graph" :
                           "Damaged or mismatched component");
    }
#ifdef KIT_NEEDS_LIBATOMIC
    void *atomic=dlopen("libatomic.so.1",RTLD_NOW|RTLD_LOCAL);
    if (!atomic) stop("System library libatomic.so.1 is missing. Install the libatomic runtime.");
    dlclose(atomic);
#endif
}
static int run_local(const char *app,const char *action) {
    char path[CAP];
    if (action && !strcmp(action,"check")) {
        verify_files(app);
        set("LMX_CHECK_KIT",app);
#ifdef KIT_WINDOW
        set("LMX_CHECK_WINDOW","1");
#else
        set("LMX_CHECK_WINDOW",NULL);
#endif
        join(path,app,"check" SEP "lmx" EXE);
        puts("OK: program files, graphs and libraries");
        fflush(stdout);
#ifdef KIT_WINDOW
    } else if (!action || !strcmp(action,"window")) {
        join(path,app,"window" SEP "lmx_commander" EXE);
#endif
    } else {
        join(path,app,"terminal" SEP "lmx_commander" EXE);
    }
#ifndef _WIN32
    /* A local launch opens no connection. Alt+N can ask the same launcher
       to start its paired client, with the same profile as 'mix panel'. */
    if (!action || strcmp(action,"check")) {
        char launcher[CAP];
        join(launcher,app,"mix");
        set("LMX_COMMANDER_MIX",launcher);
    }
#endif
    char *args[]={path,NULL};
    return launch(args);
}
