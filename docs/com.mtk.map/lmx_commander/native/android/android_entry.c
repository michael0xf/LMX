/* Android entry for the translated Commander. The kernel looks for the
   program graph beside the binary named by /proc/self/exe. On Android that
   path is the app process, so this wrapper reports a file in the app
   directory and SDL_main starts the generated program from there. */
#ifndef _GNU_SOURCE
#define _GNU_SOURCE
#endif
#include "app_data.h"
#include <SDL3/SDL.h>
#include <jni.h>
#include "../port_busy.h"

/* Only the Activity can keep animating while the SDL thread closes the
   program and tears down its surface. Fall back to the shared ring if the
   Activity is unavailable, e.g. during Android-initiated destruction. */
int nc_busy_exit(void) {
    JNIEnv *env = (JNIEnv *)SDL_GetAndroidJNIEnv();
    if (!env || (*env)->ExceptionCheck(env)) return 0;
    jobject activity = (jobject)SDL_GetAndroidActivity();
    jclass cls = activity ? (*env)->GetObjectClass(env, activity) : NULL;
    jmethodID show = cls ? (*env)->GetMethodID(env, cls, "lmxShowExit", "([I)Z") : NULL;
    jintArray palette = show ? (*env)->NewIntArray(env, 8) : NULL;
    jboolean shown = JNI_FALSE;
    if (palette) {
        jint colors[8];
        for (int i = 0; i < 8; ++i)
            colors[i] = (jint)(0xff000000u | nc_busy_rgb(i, 0));
        (*env)->SetIntArrayRegion(env, palette, 0, 8, colors);
        if (!(*env)->ExceptionCheck(env))
            shown = (*env)->CallBooleanMethod(env, activity, show, palette);
        (*env)->DeleteLocalRef(env, palette);
    }
    if ((*env)->ExceptionCheck(env)) {
        (*env)->ExceptionClear(env);
        shown = JNI_FALSE;
    }
    if (cls) (*env)->DeleteLocalRef(env, cls);
    if (activity) (*env)->DeleteLocalRef(env, activity);
    return shown == JNI_TRUE;
}

int nc_commander_main(int argc, char **argv);

int SDL_main(int argc, char **argv) {
    (void)argc;
    (void)argv;
    if (!nc_android_prepare(SDL_GetAndroidInternalStoragePath())) {
        fprintf(stderr, "LMX Commander: the Android files directory is not available.\n");
        return 1;
    }
    char *args[] = { nc_android_program, NULL };
    return nc_commander_main(1, args);
}
