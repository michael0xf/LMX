#ifndef LMX_APP_ROOT_H
#define LMX_APP_ROOT_H

/* The portable directory belongs to the executable or Embedded library,
   never to the caller's working directory or login profile. A launcher
   may supply the canonical kit root explicitly. Return UTF-8 in out. */
#include <stddef.h>
#include <stdlib.h>
#include <string.h>
#ifdef _WIN32
#include <windows.h>
/* Some MinGW headers default to WINVER 0x0502 and hide this flag.
   Keep strict UTF-16 conversion even when building with that SDK. */
#ifndef WC_ERR_INVALID_CHARS
#define WC_ERR_INVALID_CHARS 0x00000080
#endif
#elif defined(LMX_LOADER_EXPORT)
#include <dlfcn.h>
/* dladdr can give a relative path. Resolve it when the library loads,
   before the host changes its working directory. */
static char lmx_library_image[4096];
static void __attribute__((constructor)) lmx_library_location(void) {
    Dl_info info;
    if (dladdr(lmx_library_image,&info) && info.dli_fname) {
        char *p=realpath(info.dli_fname,NULL);
        if (p && strlen(p)<sizeof lmx_library_image) strcpy(lmx_library_image,p);
        free(p);
    }
}
#elif defined(__APPLE__)
#include <mach-o/dyld.h>
#elif defined(__linux__)
#include <unistd.h>
#endif

static int lmx_app_root(char *out,size_t cap) {
    char path[4096], *slash;
    int explicit_root;
#ifdef _WIN32
    WCHAR wide[4096];
    HMODULE module=NULL;
    DWORD n;
    SetLastError(ERROR_SUCCESS);
    n=GetEnvironmentVariableW(L"LMX_APP_DIR",wide,4096);
    explicit_root=n!=0;
    if (!explicit_root) {
        if (GetLastError()!=ERROR_ENVVAR_NOT_FOUND) return 0;
#ifdef LMX_LOADER_EXPORT
        static const WCHAR anchor=0;
        if (!GetModuleHandleExW(GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS |
                                GET_MODULE_HANDLE_EX_FLAG_UNCHANGED_REFCOUNT,&anchor,&module)) return 0;
#endif
        n=GetModuleFileNameW(module,wide,4096);
    }
    if (!n || n>=4096 || !WideCharToMultiByte(CP_UTF8,WC_ERR_INVALID_CHARS,wide,-1,
                                               path,sizeof path,NULL,NULL)) return 0;
    for (slash=path; *slash; ++slash) if (*slash=='/') *slash='\\';
    if (!((path[0] && path[1]==':' && path[2]=='\\') || (path[0]=='\\' && path[1]=='\\'))) return 0;
#define LMX_PATH_SEPARATOR '\\'
#else
    const char *base=getenv("LMX_APP_DIR");
    explicit_root=base!=NULL;
    if (explicit_root) {
        if (*base!='/' || strlen(base)>=sizeof path) return 0;
        strcpy(path,base);
    } else {
#if defined(__ANDROID__)
        /* The activity supplies its own private storage directory. */
        return 0;
#elif defined(LMX_LOADER_EXPORT)
        if (!lmx_library_image[0]) return 0;
        strcpy(path,lmx_library_image);
#elif defined(__APPLE__)
        char image[4096],*p;
        uint32_t n=sizeof image;
        if (_NSGetExecutablePath(image,&n)!=0) return 0;
        p=realpath(image,NULL);
        if (!p) return 0;
        if (strlen(p)>=sizeof path) { free(p); return 0; }
        strcpy(path,p);
        free(p);
#elif defined(__linux__)
        ssize_t n=readlink("/proc/self/exe",path,sizeof path);
        if (n<=0 || (size_t)n>=sizeof path) return 0;
        path[n]=0;
#else
        return 0;
#endif
    }
#define LMX_PATH_SEPARATOR '/'
#endif
    if (!explicit_root) {
        slash=strrchr(path,LMX_PATH_SEPARATOR);
        if (!slash) return 0;
        *slash=0;
#if !defined(LMX_INSTALL_STANDALONE) && !defined(LMX_LOADER_EXPORT)
#ifndef LMX_KIT_LAUNCHER
        /* Only Commander companions live one level below the launchers. */
        slash=strrchr(path,LMX_PATH_SEPARATOR);
        if (slash && (!strcmp(slash+1,"window") || !strcmp(slash+1,"terminal"))) *slash=0;
#endif
#ifdef __APPLE__
        /* macos_launch.sh moves the full kit into the application bundle.
           A file beside the .app remains writable across kit updates. */
        {
            const char tail[]=".app/Contents/Resources";
            size_t n=strlen(path), len=sizeof tail-1;
            if (n>len && !strcmp(path+n-len,tail)) {
                path[n-len]=0;
                slash=strrchr(path,'/');
                if (!slash) return 0;
                *slash=0;
            }
        }
#endif
#endif
    }
    if (!*path || strlen(path)>=cap) return 0;
    strcpy(out,path);
    return 1;
#undef LMX_PATH_SEPARATOR
}
#endif
