#ifndef NC_ANDROID_APP_DATA_H
#define NC_ANDROID_APP_DATA_H

#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>

static char nc_android_program[PATH_MAX];
static char nc_android_data[PATH_MAX];

/* Both editions get the private filesDir, never the external storage path.
   The shared data resolver appends "data" to LMX_APP_DIR itself. */
static int nc_android_prepare(const char *files) {
    struct stat st;
    nc_android_program[0] = 0;
    if (!files || files[0] != '/' || !files[1] ||
        strlen(files) + sizeof "/data/lmx" > sizeof nc_android_program)
        return 0;
    strcpy(nc_android_data, files);
    strcat(nc_android_data, "/data");
    if (mkdir(nc_android_data, 0700) != 0 && errno != EEXIST) return 0;
    if (lstat(nc_android_data, &st) != 0 || !S_ISDIR(st.st_mode)) return 0;
    if (setenv("LMX_APP_DIR", files, 1) != 0 ||
        setenv("HOME", nc_android_data, 1) != 0 ||
        setenv("TMPDIR", nc_android_data, 1) != 0 ||
        chdir(nc_android_data) != 0)
        return 0;
    strcpy(nc_android_program, nc_android_data);
    strcat(nc_android_program, "/lmx");
    return 1;
}

/* The generated kernel locates its graph next to the reported executable. */
ssize_t nc_android_readlink(const char *path, char *buffer, size_t size) {
    if (path && !strcmp(path, "/proc/self/exe") && nc_android_program[0]) {
        size_t n = strlen(nc_android_program);
        if (n > size) n = size;
        memcpy(buffer, nc_android_program, n);
        return (ssize_t)n;
    }
    return readlink(path, buffer, size);
}

#endif
