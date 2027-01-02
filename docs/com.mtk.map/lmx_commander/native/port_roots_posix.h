#ifndef LMX_COMMANDER_PORT_ROOTS_POSIX_H
#define LMX_COMMANDER_PORT_ROOTS_POSIX_H
/* Included after nr_add. The caller has already inserted /. */
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#if defined(__APPLE__)
#include <sys/mount.h>
#elif defined(__linux__) || defined(__wasi__)
#include <fcntl.h>
#include <unistd.h>
#endif

static const struct {
    const char *key, *name;
} nr_folders[] = {
    {"XDG_DESKTOP_DIR", "Desktop"}, {"XDG_DOCUMENTS_DIR", "Documents"},
    {"XDG_DOWNLOAD_DIR", "Downloads"}, {"XDG_MUSIC_DIR", "Music"},
    {"XDG_PICTURES_DIR", "Pictures"}, {"XDG_PUBLICSHARE_DIR", "Public"},
#if defined(__APPLE__)
    {"XDG_VIDEOS_DIR", "Movies"}, {NULL, "Applications"},
#else
    {"XDG_VIDEOS_DIR", "Videos"}, {"XDG_TEMPLATES_DIR", "Templates"},
#endif
    {NULL, NULL}
};

static int nr_shortcut(cJSON *list, const char *base, const char *name) {
    char path[PATH_MAX];
    struct stat st;
    if (name) {
        int n = snprintf(path, sizeof path, "%s%s%s", base,
                         base[strlen(base)-1] == '/' ? "" : "/", name);
        if (n < 0 || (size_t)n >= sizeof path) return 1;
        base = path;
    }
    if (stat(base, &st) != 0) return errno != ENOMEM;
    if (!S_ISDIR(st.st_mode)) return 1;
    /* Match the canonical path used by NcDirectory when returning via .. */
    char *resolved = realpath(base, NULL);
    if (!resolved) return errno != ENOMEM;
    int ok = nr_add(list, resolved, NULL, 0);
    free(resolved);
    return ok;
}

#if defined(__linux__) || defined(__wasi__)
/* Read the quoted paths written by xdg-user-dirs-update. Never source the
   file or expand anything except a leading $HOME. */
static int nr_xdg_line(cJSON *list, const char *home, char *line) {
    char *p = line + strspn(line, " \t"), *to, *value;
    size_t i, n = strcspn(p, " \t=");
    for (i = 0; nr_folders[i].key; ++i)
        if (strlen(nr_folders[i].key) == n && !strncmp(p, nr_folders[i].key, n)) break;
    if (!nr_folders[i].key) return 1;
    p += n;
    p += strspn(p, " \t");
    if (*p++ != '=') return 1;
    p += strspn(p, " \t");
    if (*p++ != '"') return 1;
    if (!strncmp(p, "$HOME/", 6)) p += 6;
    else if (!strncmp(p, "${HOME}/", 8)) p += 8;
    else if (*p == '/') home = NULL;
    else return 1;
    value = to = p;
    while (*p && *p != '"') {
        if (*p == '\\' && p[1]) ++p;
        else if (*p == '$' || *p == '`') return 1;
        *to++ = *p++;
    }
    if (*p++ != '"') return 1;
    p += strspn(p, " \t\r\n");
    if (*p && *p != '#') return 1;
    *to = 0;
    return home ? nr_shortcut(list, home, value) : nr_shortcut(list, value, NULL);
}

static int nr_xdg(cJSON *list, const char *home) {
    const char *config = getenv("XDG_CONFIG_HOME");
    char path[PATH_MAX], *line = NULL;
    struct stat st;
    size_t size = 0;
    FILE *file;
    int fd;
    int ok = 1, n = config && *config == '/'
        ? snprintf(path, sizeof path, "%s/user-dirs.dirs", config)
        : snprintf(path, sizeof path, "%s/.config/user-dirs.dirs", home);
    if (n < 0 || (size_t)n >= sizeof path) return 1;
    /* A FIFO in place of the optional file must not stall a refresh. */
    fd = open(path, O_RDONLY | O_CLOEXEC | O_NONBLOCK);
    if (fd < 0) return errno != ENOMEM && errno != EMFILE && errno != ENFILE;
    if (fstat(fd, &st) || !S_ISREG(st.st_mode)) {
        close(fd);
        return 1;
    }
    file = fdopen(fd, "r");
    if (!file) { close(fd); return 0; }
    while (ok && getline(&line, &size, file) >= 0)
        ok = nr_xdg_line(list, home, line);
    if (!feof(file) && errno == ENOMEM) ok = 0;
    free(line);
    fclose(file);
    return ok;
}

/* mountinfo encodes space, tab, newline and backslash as octal escapes. */
static int nr_unescape(char *p) {
    char *out = p;
    while (*p) {
        if (*p == '\\') {
            int c;
            if (p[1] < '0' || p[1] > '3' || p[2] < '0' || p[2] > '7' ||
                p[3] < '0' || p[3] > '7') return 0;
            c = (p[1]-'0')*64 + (p[2]-'0')*8 + (p[3]-'0');
            if (!c) return 0;
            *out++ = (char)c;
            p += 4;
        } else *out++ = *p++;
    }
    *out = 0;
    return 1;
}

static int nr_under(const char *path, const char *dir) {
    size_t n = strlen(dir);
    return !strncmp(path, dir, n) && (!path[n] || path[n] == '/');
}

static int nr_mount_line(cJSON *list, char *line) {
    static const char *const pseudo[] = {
        "proc", "sysfs", "devtmpfs", "devpts", "cgroup", "cgroup2", "autofs",
        "debugfs", "tracefs", "securityfs", "configfs", "pstore", "efivarfs",
        "fusectl", "fuse.portal", "hugetlbfs", "mqueue", "nsfs", "bpf",
        "rpc_pipefs", NULL
    };
    char *save, *root, *path, *field, *type;
    size_t i;
    /* id, parent, major:minor, root, mountpoint, options, optional fields,
       separator, filesystem, source, superblock options */
    if (!strtok_r(line, " ", &save) || !strtok_r(NULL, " ", &save) ||
        !strtok_r(NULL, " ", &save)) return 1;
    root = strtok_r(NULL, " ", &save);
    path = strtok_r(NULL, " ", &save);
    if (!root || *root != '/' || !path || *path != '/' || !nr_unescape(path) ||
        !path[1] || nr_under(path, "/proc") || nr_under(path, "/sys") ||
        nr_under(path, "/dev") || nr_under(path, "/snap") ||
        nr_under(path, "/var/lib/docker") || nr_under(path, "/var/lib/containers"))
        return 1;
    if (!strtok_r(NULL, " ", &save)) return 1;
    do field = strtok_r(NULL, " ", &save); while (field && strcmp(field, "-"));
    if (!field || !(type = strtok_r(NULL, " ", &save)) ||
        !strtok_r(NULL, " ", &save) || !strtok_r(NULL, " \n", &save)) return 1;
    for (i = 0; pseudo[i]; ++i) if (!strcmp(type, pseudo[i])) return 1;

    /* Keep user RAM disks, excluding the OS runtime trees. */
    if ((!strcmp(type, "tmpfs") || !strcmp(type, "ramfs")) &&
        (!strcmp(path, "/tmp") || nr_under(path, "/run/user") ||
         !strcmp(path, "/run") || nr_under(path, "/run/lock") ||
         nr_under(path, "/sys") || nr_under(path, "/var/run"))) return 1;

    /* A filesystem root is a directory. Only a subtree bind can name a
       single file. Don't probe network shares or userspace filesystems. */
    if (strcmp(root, "/") && strncmp(type, "nfs", 3) && strncmp(type, "fuse", 4) &&
        strcmp(type, "cifs") && strcmp(type, "smb3") && strcmp(type, "9p") &&
        strcmp(type, "ceph")) {
        struct stat st;
        if (lstat(path, &st) != 0) return errno != ENOMEM;
        if (!S_ISDIR(st.st_mode)) return 1;
    }
    return nr_add(list, path, NULL, 1);
}

static int nr_mountinfo(cJSON *list, FILE *file) {
    char *line = NULL;
    size_t size = 0;
    int ok = 1;
    while (ok && getline(&line, &size, file) >= 0)
        ok = nr_mount_line(list, line);
    free(line);
    return ok && feof(file) && !ferror(file);
}
#endif

static int nr_discover(cJSON *list) {
    const char *home = getenv("HOME");
    if (home && *home == '/') {
        size_t i;
        if (!nr_shortcut(list, home, NULL)) return 0;
#if defined(__linux__) || defined(__wasi__)
        if (!nr_xdg(list, home)) return 0;
#endif
        for (i = 0; nr_folders[i].name; ++i)
            if (!nr_shortcut(list, home, nr_folders[i].name)) return 0;
    }
#if defined(__APPLE__)
    /* The reentrant variant gives each worker a private snapshot. */
    struct statfs *mounts = NULL;
    int i, count = getmntinfo_r_np(&mounts, MNT_NOWAIT), ok = count > 0;
    for (i = 0; ok && i < count; ++i) {
        const char *path = mounts[i].f_mntonname;
        if ((mounts[i].f_flags & (MNT_DONTBROWSE | MNT_ROOTFS)) ||
            *path != '/' || !path[1] || !strncmp(path, "/System/", 8) ||
            !strcmp(mounts[i].f_fstypename, "devfs") ||
            !strcmp(mounts[i].f_fstypename, "autofs")) continue;
        ok = nr_add(list, path, NULL, 1);
    }
    free(mounts);
    return ok;
#elif defined(__linux__) || defined(__wasi__)
    const char *path = "/proc/self/mountinfo";
#ifdef NC_SDL_TEST
    /* Use the test desktop's removable volumes instead of publishing
       paths mounted by the machine running the screenshot suite. */
    const char *fixture = getenv("LMX_SDL_MOUNTINFO");
    if (fixture && *fixture) path = fixture;
#endif
    FILE *file = fopen(path, "r");
    int ok;
    if (!file) return errno == ENOENT || errno == EACCES || errno == EPERM;
    ok = nr_mountinfo(list, file);
    fclose(file);
    return ok;
#else
    return 1;
#endif
}
#endif
