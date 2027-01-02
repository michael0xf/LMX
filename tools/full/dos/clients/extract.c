/* Expand the release in FreeDOS with its own minizip and zlib. The host
   independently compares the resulting FAT16 names and bytes to the ZIP. */
#include <errno.h>
#include <stdio.h>
#include <string.h>
#include <sys/stat.h>
#include "contrib/minizip/unzip.h"

#ifdef LMX_R34_FOPEN
#undef fopen64
/* The old ioapi.o was built with fopen64, absent from DJGPP 2.05.
   These kits fit entirely in the 32-bit FAT16 disk. */
FILE *fopen64(const char *path, const char *mode) { return fopen(path, mode); }
#endif

static char name[128];
static unsigned char block[32768];
#define CHECK(x) do { if (!(x)) { printf("FAIL %d %s (%s, errno %d)\n", __LINE__, #x, name, errno); return 1; } } while (0)

int main(void)
{
    zlib_filefunc_def io;
    fill_fopen_filefunc(&io);
    unzFile archive = unzOpen2("FULL.ZIP", &io);
    CHECK(archive);
    int status = unzGoToFirstFile(archive);
    unsigned files = 0;
    unsigned long total = 0;
    while (status == UNZ_OK) {
        unz_file_info info;
        CHECK(unzGetCurrentFileInfo(archive, &info, name, sizeof name, NULL, 0, NULL, 0) == UNZ_OK);
        CHECK(info.size_filename && info.size_filename < sizeof name);
        name[info.size_filename] = 0;
        CHECK(strlen(name) == info.size_filename && !strncmp(name, "LMX/", 4));
        CHECK(!strchr(name, ':') && !strchr(name, '\\') && !strstr(name, ".."));
        for (char *p = name; *p; ++p) {
            if (*p != '/') continue;
            *p = 0;
            CHECK(!mkdir(name, 0777) || errno == EEXIST);
            *p = '/';
        }
        if (name[info.size_filename - 1] != '/') {
            CHECK(unzOpenCurrentFile(archive) == UNZ_OK);
            FILE *out = fopen(name, "wb");
            CHECK(out);
            unsigned long size = 0;
            int got;
            while ((got = unzReadCurrentFile(archive, block, sizeof block)) > 0) {
                CHECK(fwrite(block, 1, got, out) == (size_t)got);
                size += got;
            }
            CHECK(!got && size == info.uncompressed_size);
            CHECK(!fclose(out));
            CHECK(unzCloseCurrentFile(archive) == UNZ_OK); /* verifies CRC32 */
            ++files;
            total += size;
        }
        status = unzGoToNextFile(archive);
    }
    CHECK(status == UNZ_END_OF_LIST_OF_FILE && unzClose(archive) == UNZ_OK);
    printf("PASS FAT16 %u files %lu bytes\n", files, total);
    return 0;
}
