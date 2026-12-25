#ifndef NC_WIN_DIRENT_H
#define NC_WIN_DIRENT_H
/* The panel and recursive copy both consume one UTF-8 name at a time. */
#include <sys/types.h>
#define DT_UNKNOWN 0
#define DT_DIR 4
#define DT_REG 8
#define DT_LNK 10
struct dirent {
    unsigned char d_type;
    char d_name[1024];
};
typedef struct nc_win_dir DIR;
typedef struct {
    unsigned long long st_dev, st_ino;
    unsigned st_mode;
    long long st_size;
    struct timespec st_ctim, st_mtim;
} NcDirectoryStat;
typedef NcDirectoryStat CmdFsStat;
#endif
