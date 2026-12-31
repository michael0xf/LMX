/* Linux host, no special permissions or device:
   cc -std=c99 -D_GNU_SOURCE -Wall -Wextra -Werror tests/sysinfo.c -o /tmp/sysinfo && /tmp/sysinfo
   Also compile with -D__ANDROID__ to exercise the Android volume policy. */
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "../port_sysinfo.h"

static int contains(int section,const char *text) {
    for (int i=0;nc_sys_line(section,i);i++)
        if (strstr(nc_sys_line(section,i),text)) return 1;
    return 0;
}

int main(void) {
    assert(!nc_sys_line(-1,0) && !nc_sys_line(0,-1) && !nc_sys_line(NC_SYS_SECTIONS,0));
    nc_sys_add(0,"Первый\nвторой\t%s","\xff\xe2\x82");
    assert(!strcmp(nc_sys_line(0,0),"Первый?второй????"));
    nc_sys_close();
#if defined(__linux__) || defined(__ANDROID__)
    struct statvfs fs={0};
    fs.f_frsize=1024;
    fs.f_bsize=4096;
    fs.f_blocks=100;
    fs.f_bfree=22;
    fs.f_bavail=16;
    nc_sys_usage(&fs);
    assert(!strcmp(nc_sys_line(0,0),"Всего 100 КиБ"));
    assert(!strcmp(nc_sys_line(0,1),"Занято 83% · 78.0 КиБ"));
    assert(!strcmp(nc_sys_line(0,2),"Доступно 16.0 КиБ"));
    assert(!nc_sys_line(0,3));
    nc_sys_close();
    fs.f_blocks=fs.f_bfree=fs.f_bavail=0;
    nc_sys_usage(&fs);
    assert(contains(0,"Занято 0%"));
    nc_sys_close();
    NcSysMounts seen={0};
    nc_sys_disk(&seen,"/","корень");
    nc_sys_disk(&seen,"/./","повтор");
    nc_sys_disk(&seen,"/dev/null","файл");
    nc_sys_disk(&seen,NULL,"нет пути");
    assert(seen.count==1 && !nc_sys_line(0,4));
    free(seen.id);
#endif
    for (int pass=0;pass<3;pass++) {
        assert(nc_sys_refresh());
        for (int n=0;n<NC_SYS_SECTIONS;n++) {
            assert(nc_sys_line(n,0));
            for (int i=0;nc_sys_line(n,i);i++) {
                const char *text=nc_sys_line(n,i);
                assert(*text && !strpbrk(text,"\r\n\t"));
                assert(text==nc_sys_line(n,i));
            }
        }
#if defined(__linux__) || defined(__ANDROID__) || defined(__APPLE__) || defined(_WIN32)
        assert(contains(0,"Всего") && contains(0,"Занято") && contains(0,"Доступно"));
        assert(contains(1,"Всего") && contains(2,"Активных логических CPU"));
        char pid[64];
#ifdef _WIN32
        assert(contains(3,"Windows"));
        snprintf(pid,sizeof pid,"PID %lu",(unsigned long)GetCurrentProcessId());
#else
        assert(contains(1,"Swap") && contains(2,"Архитектура") && contains(3,"Ядро"));
        snprintf(pid,sizeof pid,"PID %ld",(long)getpid());
#endif
        assert(contains(4,pid) && contains(5,"Страница памяти"));
#else
        assert(contains(0,"Нет доступных данных"));
#endif
    }
    nc_sys_close();
    nc_sys_close();
    assert(!nc_sys_line(0,0));
    puts("PASS sysinfo sections, df usage, deduplication, text, refresh and close");
    return 0;
}
