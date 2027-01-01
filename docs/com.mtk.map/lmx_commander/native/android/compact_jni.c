/* Compact Android loader: run the translated program and return its output. */
#ifndef _GNU_SOURCE
#define _GNU_SOURCE
#endif
#include <jni.h>
#include <fcntl.h>
#include "app_data.h"

int lmx_compact_run(int argc, char **argv);

JNIEXPORT void JNICALL
Java_com_mtk_lmx_compact_LmxCompactActivity_nativeHome(JNIEnv *env, jclass self, jstring home) {
    (void)self;
    const char *path = (*env)->GetStringUTFChars(env, home, NULL);
    if (!path) return;
    nc_android_prepare(path);
    (*env)->ReleaseStringUTFChars(env, home, path);
}

JNIEXPORT jstring JNICALL
Java_com_mtk_lmx_compact_LmxCompactActivity_nativeRun(JNIEnv *env, jclass self, jobjectArray args) {
    (void)self;
    if (!nc_android_program[0])
        return (*env)->NewStringUTF(env, "LMX Compact: the Android data directory is not available.\n");
    int argc = args ? (*env)->GetArrayLength(env, args) : 0;
    char **argv = calloc((size_t)argc + 2, sizeof(char *));
    if (!argv) return (*env)->NewStringUTF(env, "LMX Compact: out of memory.\n");
    argv[0] = nc_android_program;
    for (int i = 0; i < argc; ++i) {
        jstring item = (jstring)(*env)->GetObjectArrayElement(env, args, i);
        const char *text = item ? (*env)->GetStringUTFChars(env, item, NULL) : NULL;
        argv[i + 1] = text ? strdup(text) : strdup("");
        if (item && text) (*env)->ReleaseStringUTFChars(env, item, text);
        if (item) (*env)->DeleteLocalRef(env, item);
    }
    argv[argc + 1] = NULL;

    char templ[PATH_MAX + sizeof "/lmx-compact-XXXXXX"];
    snprintf(templ, sizeof templ, "%s/lmx-compact-XXXXXX", nc_android_data);
    int fd = mkstemp(templ);
    // Only the :loader service enters this section. Keep both streams
    // together, including diagnostics, and never redirect the graphics process.
    if (fd >= 0) unlink(templ);
    fflush(stdout);
    fflush(stderr);
    int saved_out = dup(STDOUT_FILENO);
    int saved_err = dup(STDERR_FILENO);
    int status = 0;
    int captured = fd >= 0 && saved_out >= 0 && saved_err >= 0 &&
                   dup2(fd, STDOUT_FILENO) >= 0 && dup2(fd, STDERR_FILENO) >= 0;
    if (captured) {
        status = lmx_compact_run(argc + 1, argv);
        fflush(stdout);
        fflush(stderr);
    }
    if (saved_out >= 0) {
        dup2(saved_out, STDOUT_FILENO);
        close(saved_out);
    }
    if (saved_err >= 0) {
        dup2(saved_err, STDERR_FILENO);
        close(saved_err);
    }
    for (int i = 1; i <= argc; ++i) free(argv[i]);
    free(argv);
    if (!captured) {
        if (fd >= 0) close(fd);
        return (*env)->NewStringUTF(env, "LMX Compact: cannot capture command output.\n");
    }

    off_t length = lseek(fd, 0, SEEK_CUR);
    char *text = length > 0 ? malloc((size_t)length + 1) : NULL;
    size_t used = 0;
    while (text && used < (size_t)length) {
        ssize_t n = pread(fd, text + used, (size_t)length - used, (off_t)used);
        if (n < 0 && errno == EINTR) continue;
        if (n <= 0) break;
        used += (size_t)n;
    }
    close(fd);
    if (!text || used != (size_t)length) {
        free(text);
        char fallback[96];
        snprintf(fallback, sizeof fallback, length == 0
                 ? "LMX Compact finished with status %d.\n"
                 : "LMX Compact: failed to read output (status %d).\n", status);
        return (*env)->NewStringUTF(env, fallback);
    }
    text[used] = 0;
    jstring result = (*env)->NewStringUTF(env, text);
    free(text);
    return result;
}
