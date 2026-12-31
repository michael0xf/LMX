#ifndef LMX_COMMANDER_PORT_APPS_H
#define LMX_COMMANDER_PORT_APPS_H

/* Shell known folders cover Start menu directories moved off the profile
 * drive. Keep the same dynamic lookup as win/port_roots.h for TinyCC. */
#if defined(_WIN32)
#include <windows.h>
#include <stdlib.h>
#define nc_apps_windows 1
#ifndef LOAD_LIBRARY_SEARCH_SYSTEM32
#define LOAD_LIBRARY_SEARCH_SYSTEM32 0x00000800
#endif
typedef HRESULT (WINAPI *NcAppsGetFolder)(const GUID *,DWORD,HANDLE,WCHAR **);
typedef void (WINAPI *NcAppsFreeFolder)(void *);
static int nc_apps_folder(int index,char *out,int cap) {
    static const GUID ids[]={
        {0xa77f5d77,0x2e2b,0x44c3,{0xa6,0xa2,0xab,0xa6,0x01,0x05,0x4a,0x51}}, /* Programs */
        {0x0139d44e,0x6afe,0x49f2,{0x86,0x90,0x3d,0xaf,0xca,0xe6,0xff,0xb8}}  /* CommonPrograms */
    };
    if (index<0 || index>=2) return 0;
    HMODULE shell=LoadLibraryExW(L"shell32.dll",NULL,LOAD_LIBRARY_SEARCH_SYSTEM32);
    HMODULE ole=LoadLibraryExW(L"ole32.dll",NULL,LOAD_LIBRARY_SEARCH_SYSTEM32);
    NcAppsGetFolder get=shell?(NcAppsGetFolder)GetProcAddress(shell,"SHGetKnownFolderPath"):NULL;
    NcAppsFreeFolder release=ole?(NcAppsFreeFolder)GetProcAddress(ole,"CoTaskMemFree"):NULL;
    WCHAR *folder=NULL;
    int n=0;
    if (get && release && SUCCEEDED(get(&ids[index],0x4000,NULL,&folder)) &&
        folder && ((folder[0]|32)>='a' && (folder[0]|32)<='z') && folder[1]==':' && folder[2]=='\\')
        n=WideCharToMultiByte(CP_UTF8,0x80,folder,-1,out,cap,NULL,NULL);
    if (folder) release(folder);
    if (ole) FreeLibrary(ole);
    if (shell) FreeLibrary(shell);
    return n;
}
#else
#define nc_apps_windows 0
#define nc_apps_folder(index,out,cap) 0
#endif

#ifdef __APPLE__
#define nc_apps_mac 1
#else
#define nc_apps_mac 0
#endif

#if defined(__ANDROID__) && !defined(NC_GUI)
#define nc_item_system 0
#else
#define nc_item_system 1
#endif

#if defined(__ANDROID__) && defined(NC_GUI)
#define nc_apps_android 1
#include "port_android_apps.h"
#else
#define nc_apps_android 0
#define nc_apps_android_refresh() 0
#define nc_apps_android_count() 0
#define nc_apps_android_label(index,out,cap) 0
#define nc_apps_android_pack(index,out,cap) 0
#define nc_apps_android_launch(pack) 0
#define nc_apps_android_stamp(info,pack) ((void)0)
#endif

/* Launch the selected installed item through its system handler. Never
 * pass desktop-file contents to an interpreter, or look up a helper in PATH.
 * The test GUI and explicit fixture catalogues are display-only. */
#if defined(NC_SDL_TEST) || !nc_item_system
#define nc_apps_can_start() 0
#define nc_apps_start(path) 0
#elif defined(_WIN32)
typedef HINSTANCE (WINAPI *NcAppsExecute)(HWND,LPCWSTR,LPCWSTR,LPCWSTR,LPCWSTR,INT);
static int nc_apps_can_start(void) { return getenv("LMX_APPLICATIONS")==NULL; }
static int nc_apps_start(const char *path) {
    if (!nc_apps_can_start() || !path || *path!='/' || !path[1] || path[2]!=':') return 0;
    WCHAR wide[8192];
    if (!MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,path+1,-1,wide,8192)) return 0;
    for (WCHAR *p=wide;*p;++p) if (*p=='/') *p='\\';
    HMODULE shell=LoadLibraryExW(L"shell32.dll",NULL,LOAD_LIBRARY_SEARCH_SYSTEM32);
    NcAppsExecute openItem=shell?(NcAppsExecute)GetProcAddress(shell,"ShellExecuteW"):NULL;
    int ok=openItem && (INT_PTR)openItem(NULL,L"open",wide,NULL,NULL,SW_SHOWNORMAL)>32;
    if (shell) FreeLibrary(shell);
    return ok;
}
#else
#include <errno.h>
#include <fcntl.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>
#if defined(__APPLE__)
#define NC_APP_HELPER "/usr/bin/open"
#else
#define NC_APP_HELPER "/usr/bin/gio"
#endif
static int nc_apps_can_start(void) {
#ifdef __ANDROID__
    return !getenv("LMX_APPLICATIONS");
#else
    return !getenv("LMX_APPLICATIONS") && access(NC_APP_HELPER,X_OK)==0;
#endif
}
static int nc_apps_handler(const char *path,int file) {
#ifdef __ANDROID__
    if (!nc_apps_can_start() || !path || !*path) return 0;
    return nc_apps_android_launch(path);
#else
    if (!nc_apps_can_start() || !path || path[0]!='/') return 0;
#endif
    /* Only wait for the short-lived launcher. Its application is independent
     * of the UI, terminal and the lifetime of the Commander process. */
    pid_t pid=fork();
    if (pid<0) return 0;
    if (!pid) {
        int fd=open("/dev/null",O_RDWR);
        if (fd<0 || dup2(fd,0)<0 || dup2(fd,1)<0 || dup2(fd,2)<0) _exit(127);
        if (fd>2) close(fd);
        if (setsid()<0) _exit(127);
#ifdef __APPLE__
        if (file) execl(NC_APP_HELPER,"open",path,(char *)NULL);
        else execl(NC_APP_HELPER,"open","-a",path,(char *)NULL);
#else
        execl(NC_APP_HELPER,"gio",file?"open":"launch",path,(char *)NULL);
#endif
        _exit(127);
    }
    int status;
    pid_t got;
    do got=waitpid(pid,&status,0); while (got<0 && errno==EINTR);
    return got==pid && WIFEXITED(status) && WEXITSTATUS(status)==0;
}
static int nc_apps_start(const char *path) { return nc_apps_handler(path,0); }
#endif

/* Only an explicit row action opens an external viewer. An absolute path
   is one argument, not a command. Package actions are Android-only. */
static int nc_item_action(const char *path,int action) {
    if (!path || !*path || !nc_apps_can_start()) return 0;
#if defined(NC_SDL_TEST) || !nc_item_system
    (void)action;
    return 0;
#elif defined(__ANDROID__)
    JNIEnv *env=(JNIEnv *)SDL_GetAndroidJNIEnv();
    if (!env || (*env)->ExceptionCheck(env)) return 0;
    jobject activity=(jobject)SDL_GetAndroidActivity();
    jclass cls=activity?(*env)->GetObjectClass(env,activity):NULL;
    jmethodID call=cls?(*env)->GetMethodID(env,cls,"lmxItemAction","([BI)Z"):NULL;
    jsize length=(jsize)strlen(path);
    jbyteArray value=call?(*env)->NewByteArray(env,length):NULL;
    jboolean ok=JNI_FALSE;
    if (value) {
        (*env)->SetByteArrayRegion(env,value,0,length,(const jbyte *)path);
        if (!(*env)->ExceptionCheck(env))
            ok=(*env)->CallBooleanMethod(env,activity,call,value,action);
        (*env)->DeleteLocalRef(env,value);
    }
    if ((*env)->ExceptionCheck(env)) { (*env)->ExceptionClear(env); ok=JNI_FALSE; }
    if (cls) (*env)->DeleteLocalRef(env,cls);
    if (activity) (*env)->DeleteLocalRef(env,activity);
    return ok==JNI_TRUE;
#elif defined(_WIN32)
    return !action && nc_apps_start(path);
#else
    return !action && nc_apps_handler(path,1);
#endif
}

#if defined(NC_NO_AUDIO) || defined(NC_GUI)
#define NC_EXTERNAL_PLAYER 0
#else
#define NC_EXTERNAL_PLAYER 1
#endif
#if defined(NC_AUDIO) || defined(LMX_TEST_AUDIO)

/* Reopen only the descriptor pinned and checked in L2. */
#if defined(__APPLE__)
#define nc_audio_descriptor "/dev/fd/%d"
#else
#define nc_audio_descriptor "/proc/self/fd/%d"
#endif

/* Build miniaudio once with just the enabled codecs and backends.
 * Device lifetime and all filesystem access are in audio/enabled.lm2. */
#define MA_NO_WAV
#define MA_NO_FLAC
#define MA_NO_ENCODING
#define MA_NO_SSE2
#define MA_NO_AVX2
#define MA_NO_AVX512
#define MA_NO_NEON
#ifdef LMX_TEST_AUDIO
#define MA_ENABLE_ONLY_SPECIFIC_BACKENDS
#define MA_ENABLE_NULL
#endif
#define MINIAUDIO_IMPLEMENTATION
#include <miniaudio.h>
#if defined(_WIN32)
#include <port_audio.h>
#else
typedef ma_sound NcAudio;
static ma_result nc_audio_open(ma_engine *engine, int fd, int flags, ma_sound *sound) {
    char path[64];
    snprintf(path, sizeof(path), nc_audio_descriptor, fd);
    return ma_sound_init_from_file(engine,path,flags,NULL,NULL,sound);
}
#define nc_audio_close ma_sound_uninit
#endif
#endif
#endif
