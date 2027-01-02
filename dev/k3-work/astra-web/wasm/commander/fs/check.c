#include <port_operations.h>
#include <stdio.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr,"line %d: %s (%s)\n",__LINE__,#x,strerror(errno)); return 1; } } while (0)
int main(int argc, char **argv) {
    CHECK(argc == 2);
    int left = open("/left", O_RDONLY|O_DIRECTORY|O_NOFOLLOW);
    int right = open("/right", O_RDONLY|O_DIRECTORY|O_NOFOLLOW);
    CHECK(left >= 0 && right >= 0);
    if (!strcmp(argv[1], "basic")) {
        CHECK(nc_rename_exclusive(left, "source", right, "occupied") < 0 && errno == EEXIST);
        CHECK(nc_rename_exclusive(left, "source", left, "source") < 0 && errno == EEXIST);
        CHECK(nc_rename_exclusive(left, "source", right, "symlink") < 0);
        CHECK(nc_rename_exclusive(left, "source", right, "../escaped") < 0);
        CHECK(nc_rename_exclusive(left, "source", right, "escape/moved") < 0);
        CHECK(nc_rename_exclusive(left, "source", right, "/left/moved") < 0);
        CHECK(nc_rename_exclusive(left, "folder", right, "folder") < 0 && errno == ENOTSUP);
        CHECK(nc_rename_exclusive(left, "link", right, "link") < 0);
        char bad[] = "/left/file.XXXX";
        CHECK(mkstemp(bad) < 0 && errno == EINVAL);
        char outside[] = "/unknown/new.XXXXXX";
        CHECK(mkstemp(outside) < 0);
        char parent[] = "/left/../new.XXXXXX";
        CHECK(!mkdtemp(parent));
        char escape[] = "/right/escape/new.XXXXXX";
        CHECK(mkstemp(escape) < 0 && !mkdtemp(escape));
        char file[] = "/left/folder/vars.XXXXXX";
        int fd = mkstemp(file);
        CHECK(fd >= 0);
        CHECK(write(fd, "vars", 4) == 4 && close(fd) == 0);
        char dir[] = "/left/ide-XXXXXX";
        CHECK(mkdtemp(dir) == dir);
        CHECK(nc_rename_exclusive(left, "source", right, "moved") == 0);
    } else if (!strcmp(argv[1], "collision")) {
        char file[] = "/left/stage.XXXXXX";
        int fd = mkstemp(file);
        CHECK(fd >= 0 && !strcmp(file, "/left/stage.BBBBBB"));
        CHECK(close(fd) == 0);
        char dir[] = "/left/session.XXXXXX";
        CHECK(mkdtemp(dir) && !strcmp(dir, "/left/session.DDDDDD"));
    } else if (!strcmp(argv[1], "random")) {
        char name[] = "/left/file.XXXXXX";
        CHECK(mkstemp(name) < 0 && !strcmp(name, "/left/file.XXXXXX") && errno == EIO);
    } else {
        CHECK(nc_rename_exclusive(left, "source", right, "moved") < 0);
    }
    CHECK(close(left) == 0 && close(right) == 0);
    return 0;
}
