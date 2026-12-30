/* Compact Android loader: run the translated program and return its output. */
#ifndef _GNU_SOURCE
#define _GNU_SOURCE
#endif
#include <jni.h>
#include <errno.h>
#include <fcntl.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

static char nc_android_program[PATH_MAX];
static char nc_android_home[PATH_MAX];

ssize_t nc_android_readlink(const char *path, char *buffer, size_t size) {
    if (path && !strcmp(path, "/proc/self/exe") && nc_android_program[0]) {
        size_t n = strlen(nc_android_program);
        if (n > size) n = size;
        memcpy(buffer, nc_android_program, n);
        return (ssize_t)n;
    }
    return readlink(path, buffer, size);
}

int lmx_loader_main(int argc, char **argv);

JNIEXPORT void JNICALL
Java_com_mtk_lmx_compact_LmxCompactActivity_nativeHome(JNIEnv *env, jobject self, jstring home) {
    (void)self;
    const char *path = (*env)->GetStringUTFChars(env, home, NULL);
    if (!path) return;
    snprintf(nc_android_home, sizeof nc_android_home, "%s", path);
    snprintf(nc_android_program, sizeof nc_android_program, "%s/lmx", path);
    (*env)->ReleaseStringUTFChars(env, home, path);
}

JNIEXPORT jstring JNICALL
Java_com_mtk_lmx_compact_LmxCompactActivity_nativeRun(JNIEnv *env, jobject self, jobjectArray args) {
    (void)self;
    int argc = args ? (*env)->GetArrayLength(env, args) : 0;
    char **argv = calloc((size_t)argc + 2, sizeof(char *));
    if (!argv) return (*env)->NewStringUTF(env, "LMX Compact: out of memory.\n");
    argv[0] = nc_android_program[0] ? nc_android_program : "lmx";
    for (int i = 0; i < argc; ++i) {
        jstring item = (jstring)(*env)->GetObjectArrayElement(env, args, i);
        const char *text = item ? (*env)->GetStringUTFChars(env, item, NULL) : NULL;
        argv[i + 1] = text ? strdup(text) : strdup("");
        if (item && text) (*env)->ReleaseStringUTFChars(env, item, text);
        if (item) (*env)->DeleteLocalRef(env, item);
    }
    argv[argc + 1] = NULL;

    if (nc_android_home[0]) {
        setenv("HOME", nc_android_home, 1);
        setenv("TMPDIR", nc_android_home, 1);
        chdir(nc_android_home);
    }

    char templ[PATH_MAX];
    snprintf(templ, sizeof templ, "%s/lmx-compact-XXXXXX",
             nc_android_home[0] ? nc_android_home : "/data/local/tmp");
    int fd = mkstemp(templ);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
    int saved_out = dup(STDOUT_FILENO);
    int saved_err = dup(STDERR_FILENO);
    if (fd >= 0) {
        dup2(fd, STDOUT_FILENO);
        dup2(fd, STDERR_FILENO);
    }
    int status = lmx_loader_main(argc + 1, argv);
    fflush(stdout);
    fflush(stderr);
    if (saved_out >= 0) dup2(saved_out, STDOUT_FILENO);
    if (saved_err >= 0) dup2(saved_err, STDERR_FILENO);
    if (saved_out >= 0) close(saved_out);
    if (saved_err >= 0) close(saved_err);

    char *text = NULL;
    size_t used = 0;
    if (fd >= 0) {
        lseek(fd, 0, SEEK_SET);
        size_t cap = 4096;
        text = malloc(cap);
        if (text) {
            for (;;) {
                if (used + 1024 >= cap) {
                    cap *= 2;
                    char *next = realloc(text, cap);
                    if (!next) break;
                    text = next;
                }
                ssize_t n = read(fd, text + used, 1024);
                if (n <= 0) break;
                used += (size_t)n;
            }
            text[used] = 0;
        }
        close(fd);
        unlink(templ);
    }
    for (int i = 1; i <= argc; ++i) free(argv[i]);
    free(argv);
    if (!text) {
        char fallback[80];
        snprintf(fallback, sizeof fallback, "LMX Compact finished with status %d.\n", status);
        return (*env)->NewStringUTF(env, fallback);
    }
    if (!used) {
        free(text);
        char fallback[80];
        snprintf(fallback, sizeof fallback, "LMX Compact finished with status %d.\n", status);
        return (*env)->NewStringUTF(env, fallback);
    }
    jstring result = (*env)->NewStringUTF(env, text);
    free(text);
    return result;
}
