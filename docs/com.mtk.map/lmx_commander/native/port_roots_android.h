#ifndef LMX_COMMANDER_ROOTS_ANDROID_H
#define LMX_COMMANDER_ROOTS_ANDROID_H
#include <dirent.h>
#include <errno.h>
#include <limits.h>
#include <stdlib.h>
#include <sys/stat.h>
#include <unistd.h>

/* Android's mount table includes private namespaces, APEX images and many
 * bind aliases. Never present these as user storage or assume "/" opens. */
static int nr_initial(cJSON *list) {
    (void)list;
    return 1;
}

/* Probe under the process's actual storage policy, on the worker. stat()
 * alone succeeds on directories whose contents scoped storage hides. Use
 * the same canonical path as NcDirectory and accept empty/read-only dirs. */
static int nr_android_add(cJSON *list,const char *path,const char *label,int volume) {
    char key[PATH_MAX];
    if (!path || path[0]!='/' || !realpath(path,key) || access(key,R_OK|X_OK)) return 1;
    DIR *dir=opendir(key);
    if (!dir) return 1;
    struct stat st;
    int ok=fstat(dirfd(dir),&st)==0;
    while (ok) {
        errno=0;
        struct dirent *item=readdir(dir);
        if (!item) { ok=errno==0; break; }
        if (strcmp(item->d_name,".") && strcmp(item->d_name,"..")) break;
    }
    closedir(dir);
    if (!ok) return 1;
    cJSON *row;
    cJSON_ArrayForEach(row,list) {
        const char *old=nm_string(row,"local");
        struct stat other;
        if (!strcmp(old,key) || (st.st_ino && !stat(old,&other) &&
            st.st_dev==other.st_dev && st.st_ino==other.st_ino)) return 1;
    }
    return nr_add(list,key,label,volume);
}
static int nr_bookmark(cJSON *list,const char *path) {
    return nr_android_add(list,path,NULL,0);
}

#ifdef NC_GUI
#include <jni.h>
#include <SDL3/SDL.h>

/* The activity supplies ordinary UTF-8 bytes, not JNI modified UTF-8.
 * No activity or local JNI reference survives a scan or a recreation. */
static int nr_android_storage(cJSON *list) {
    JNIEnv *env=(JNIEnv *)SDL_GetAndroidJNIEnv();
    if (!env) return 1;
    if ((*env)->PushLocalFrame(env,8)<0) { (*env)->ExceptionClear(env); return 0; }
    jobject activity=(jobject)SDL_GetAndroidActivity();
    jclass cls=activity?(*env)->GetObjectClass(env,activity):NULL;
    jmethodID get=cls?(*env)->GetMethodID(env,cls,"lmxStorageRoots","()[[B"):NULL;
    jobjectArray paths=get?(jobjectArray)(*env)->CallObjectMethod(env,activity,get):NULL;
    int volume=1,ok=1;
    jsize n=(!(*env)->ExceptionCheck(env) && paths)?(*env)->GetArrayLength(env,paths):0;
    for (jsize i=0;i<n && ok;i++) {
        jbyteArray bytes=(jbyteArray)(*env)->GetObjectArrayElement(env,paths,i);
        if ((*env)->ExceptionCheck(env)) break;
        if (!bytes) { volume=0; continue; }
        jsize len=(*env)->GetArrayLength(env,bytes);
        char path[PATH_MAX];
        if (len>0 && len<PATH_MAX) {
            (*env)->GetByteArrayRegion(env,bytes,0,len,(jbyte *)path);
            if ((*env)->ExceptionCheck(env)) break;
            path[len]=0;
            /* ClearShell uses File.getName() for the item. Keep the full
             * path for navigation, deduplication and the selected footer. */
            const char *slash=strrchr(path,'/');
            ok=nr_android_add(list,path,slash && slash[1]?slash+1:NULL,volume);
        }
        (*env)->DeleteLocalRef(env,bytes);
    }
    if ((*env)->ExceptionCheck(env)) (*env)->ExceptionClear(env);
    (*env)->PopLocalFrame(env,NULL);
    return ok;
}
#endif

static int nr_discover(cJSON *list) {
    if (!nr_android_add(list,getenv("HOME"),"home",1)) return 0;
#ifdef NC_GUI
    if (!nr_android_storage(list)) return 0;
#endif
    return nr_android_add(list,"/","/",1);
}
#endif
