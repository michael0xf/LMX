/* Linux: cc -std=c99 -D_GNU_SOURCE tests/roots_posix.c -o /tmp/roots-posix */
#include <assert.h>
#include <string.h>

typedef struct { int count, fail; } cJSON;

static int nr_add(cJSON *list, const char *path, const char *label, int volume) {
    static const char *const expected[] = {
        "/run/media/USB drive", "/mnt/a\\b", "/tmp", "/remote", "/device", "/tmp"
    };
    if (list->fail) return 0;
    assert(!label && list->count < (int)(sizeof expected / sizeof *expected));
    assert(!strcmp(path, expected[list->count]));
    assert(volume == (list->count < 5));
    ++list->count;
    return 1;
}
#include "../port_roots_posix.h"

int main(void) {
    char rows[] =
        "1 0 8:1 / / rw - ext4 /dev/sda rw\n"
        "2 1 0:1 / /proc/a rw - ext4 none rw\n"
        "3 1 0:2 / /sys rw - sysfs none rw\n"
        "4 1 0:3 / /dev/mqueue rw - mqueue none rw\n"
        "5 1 0:4 / /run rw - tmpfs tmpfs rw\n"
        "6 1 8:2 / /run/media/USB\\040drive rw shared:3 master:1 - vfat /dev/sdb rw\n"
        "7 1 0:5 / /mnt/a\\134b ro - cifs //server/share ro\n"
        "8 1 8:1 /source /tmp rw - ext4 /dev/sda rw\n"
        "9 1 8:1 /file /etc/passwd rw - ext4 /dev/sda rw\n"
        "10 1 0:6 /export /remote rw - nfs4 host:/export rw\n"
        "11 1 0:7 / /bad\\000name rw - ext4 none rw\n"
        "12 1 0:7 / /truncated rw shared:5\n"
        "13 1 8:3 / /device rw - exfat /dev/sdc rw";
    char xdg[] = " XDG_DOCUMENTS_DIR = \"$HOME/tmp\"\n";
    char ignored[] = "XDG_UNKNOWN_DIR=\"/tmp\"\n";
    cJSON list = {0, 0};
    FILE *file = fmemopen(rows, sizeof rows - 1, "r");
    assert(file && nr_mountinfo(&list, file) && list.count == 5);
    rewind(file);
    list.fail = 1;
    assert(!nr_mountinfo(&list, file));
    fclose(file);
    list.fail = 0;
    assert(nr_xdg_line(&list, "/", xdg));
    assert(nr_xdg_line(&list, "/", ignored));
    assert(list.count == 6);
    list.fail = 1;
    assert(!setenv("HOME", "/tmp", 1) && !nr_discover(&list));
    return 0;
}
