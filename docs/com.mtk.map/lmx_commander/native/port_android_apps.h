#ifndef NC_PORT_ANDROID_APPS_H
#define NC_PORT_ANDROID_APPS_H
/* Installed Android launchers. Labels and package names come from AppCatalog. */
#include <jni.h>
#include <SDL3/SDL.h>
#include <string.h>
#include <sys/stat.h>

static jclass nc_apps_cls;
static jmethodID nc_apps_refresh, nc_apps_count_id, nc_apps_label_id, nc_apps_pack_id, nc_apps_launch_id;

static int nc_apps_jni_error(JNIEnv *env) {
    if (!(*env)->ExceptionCheck(env)) return 0;
    (*env)->ExceptionClear(env);
    return 1;
}

static int nc_apps_bind(JNIEnv *env) {
    jobject activity;
    jclass activity_class, loader_class, local;
    jmethodID get_loader, load_class;
    jobject loader;
    jstring name;
    if (nc_apps_cls && nc_apps_refresh) return 1;
    activity = (jobject)SDL_GetAndroidActivity();
    if (!activity) return 0;
    activity_class = (*env)->GetObjectClass(env, activity);
    get_loader = activity_class ? (*env)->GetMethodID(env, activity_class, "getClassLoader",
                                                      "()Ljava/lang/ClassLoader;") : NULL;
    loader = get_loader ? (*env)->CallObjectMethod(env, activity, get_loader) : NULL;
    loader_class = loader ? (*env)->FindClass(env, "java/lang/ClassLoader") : NULL;
    load_class = loader_class ? (*env)->GetMethodID(env, loader_class, "loadClass",
                                                    "(Ljava/lang/String;)Ljava/lang/Class;") : NULL;
    name = load_class ? (*env)->NewStringUTF(env, "com.mtk.lmx.commander.AppCatalog") : NULL;
    local = name ? (*env)->CallObjectMethod(env, loader, load_class, name) : NULL;
    if (nc_apps_jni_error(env)) local = NULL;
    if (local) {
        nc_apps_cls = (*env)->NewGlobalRef(env, local);
        nc_apps_refresh = nc_apps_cls ? (*env)->GetStaticMethodID(env, nc_apps_cls, "refresh", "()I") : NULL;
        nc_apps_count_id = nc_apps_cls ? (*env)->GetStaticMethodID(env, nc_apps_cls, "count", "()I") : NULL;
        nc_apps_label_id = nc_apps_cls ? (*env)->GetStaticMethodID(env, nc_apps_cls, "label", "(I)Ljava/lang/String;") : NULL;
        nc_apps_pack_id = nc_apps_cls ? (*env)->GetStaticMethodID(env, nc_apps_cls, "pack", "(I)Ljava/lang/String;") : NULL;
        nc_apps_launch_id = nc_apps_cls ? (*env)->GetStaticMethodID(env, nc_apps_cls, "launch", "(Ljava/lang/String;)Z") : NULL;
        if (!nc_apps_refresh || !nc_apps_count_id || !nc_apps_label_id || !nc_apps_pack_id || !nc_apps_launch_id) {
            nc_apps_jni_error(env);
            nc_apps_cls = NULL;
        }
        (*env)->DeleteLocalRef(env, local);
    }
    if (name) (*env)->DeleteLocalRef(env, name);
    if (loader_class) (*env)->DeleteLocalRef(env, loader_class);
    if (loader) (*env)->DeleteLocalRef(env, loader);
    if (activity_class) (*env)->DeleteLocalRef(env, activity_class);
    (*env)->DeleteLocalRef(env, activity);
    return nc_apps_cls != NULL;
}

static int nc_apps_copy(JNIEnv *env, jstring text, char *out, int cap) {
    const char *s;
    size_t n;
    if (!text || !out || cap < 2) return 0;
    s = (*env)->GetStringUTFChars(env, text, NULL);
    if (nc_apps_jni_error(env) || !s) return 0;
    n = strlen(s);
    if (n >= (size_t)cap) n = (size_t)cap - 1;
    memcpy(out, s, n);
    out[n] = 0;
    (*env)->ReleaseStringUTFChars(env, text, s);
    return n > 0;
}

static int nc_apps_android_refresh(void) {
    JNIEnv *env = (JNIEnv *)SDL_GetAndroidJNIEnv();
    if (!env || !nc_apps_bind(env)) return 0;
    return (*env)->CallStaticIntMethod(env, nc_apps_cls, nc_apps_refresh);
}

static int nc_apps_android_count(void) {
    JNIEnv *env = (JNIEnv *)SDL_GetAndroidJNIEnv();
    if (!env || !nc_apps_bind(env)) return 0;
    return (*env)->CallStaticIntMethod(env, nc_apps_cls, nc_apps_count_id);
}

static int nc_apps_android_label(int index, char *out, int cap) {
    JNIEnv *env = (JNIEnv *)SDL_GetAndroidJNIEnv();
    jstring text;
    int ok;
    if (!env || !nc_apps_bind(env)) return 0;
    text = (jstring)(*env)->CallStaticObjectMethod(env, nc_apps_cls, nc_apps_label_id, index);
    if (nc_apps_jni_error(env) || !text) return 0;
    ok = nc_apps_copy(env, text, out, cap);
    (*env)->DeleteLocalRef(env, text);
    return ok;
}

static int nc_apps_android_pack(int index, char *out, int cap) {
    JNIEnv *env = (JNIEnv *)SDL_GetAndroidJNIEnv();
    jstring text;
    int ok;
    if (!env || !nc_apps_bind(env)) return 0;
    text = (jstring)(*env)->CallStaticObjectMethod(env, nc_apps_cls, nc_apps_pack_id, index);
    if (nc_apps_jni_error(env) || !text) return 0;
    ok = nc_apps_copy(env, text, out, cap);
    (*env)->DeleteLocalRef(env, text);
    return ok;
}

static int nc_apps_android_launch(const char *pack) {
    JNIEnv *env = (JNIEnv *)SDL_GetAndroidJNIEnv();
    jstring text;
    jboolean ok;
    if (!env || !pack || !nc_apps_bind(env)) return 0;
    text = (*env)->NewStringUTF(env, pack);
    if (!text) return 0;
    ok = (*env)->CallStaticBooleanMethod(env, nc_apps_cls, nc_apps_launch_id, text);
    (*env)->DeleteLocalRef(env, text);
    return !nc_apps_jni_error(env) && ok;
}

static void nc_apps_android_stamp(struct stat *info, const char *pack) {
    unsigned long hash = 5381;
    if (!info) return;
    memset(info, 0, sizeof *info);
    info->st_mode = S_IFREG | 0644;
    info->st_nlink = 1;
    info->st_size = 1;
    if (pack) for (; *pack; ++pack) hash = hash * 33u + (unsigned char)*pack;
    info->st_ino = (ino_t)hash;
    info->st_dev = 1;
}
#endif
