#ifndef LMX_COMMANDER_SYSINFO_H
#define LMX_COMMANDER_SYSINFO_H
/* A snapshot owned by the Commander UI thread. Rows stay valid until the
   next refresh/close. No subprocesses, elevated access or periodic polling. */
#include <stdarg.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { NC_SYS_DISKS, NC_SYS_MEMORY, NC_SYS_CPU, NC_SYS_OS, NC_SYS_PROCESS, NC_SYS_DEVICE, NC_SYS_SECTIONS };
typedef struct { char **lines; int count, room; } NcSysSection;
static NcSysSection nc_sys_sections[NC_SYS_SECTIONS];
static int nc_sys_failed;

static inline char *nc_sys_line(int section,int row) {
    if (section<0 || section>=NC_SYS_SECTIONS || row<0) return NULL;
    const NcSysSection *s=nc_sys_sections+section;
    return row<s->count?s->lines[row]:NULL;
}
static inline void nc_sys_close(void) {
    for (int i=0;i<NC_SYS_SECTIONS;i++) {
        NcSysSection *s=nc_sys_sections+i;
        for (int j=0;j<s->count;j++) free(s->lines[j]);
        free(s->lines);
    }
    memset(nc_sys_sections,0,sizeof nc_sys_sections);
    nc_sys_failed=0;
}

/* A mount point need not be UTF-8. Keep complete scalars, replacing
   invalid bytes and controls without changing the path used by statvfs. */
static void nc_sys_clean(char *text) {
    unsigned char *p=(unsigned char *)text;
    while (*p) {
        unsigned a=*p;
        int n=a<128?1:a<194?0:a<224?2:a<240?3:a<245?4:0;
        for (int i=1;i<n;i++) if ((p[i]&192)!=128) n=0;
        if (n>1 && ((a==194 && p[1]<160) || (a==224 && p[1]<160) ||
            (a==237 && p[1]>=160) || (a==240 && p[1]<144) || (a==244 && p[1]>=144) ||
            (a==226 && p[1]==128 && (p[2]==168 || p[2]==169)))) n=0;
        if (!n || a<32 || a==127) *p++='?';
        else p+=n;
    }
}
static void nc_sys_add(int section,const char *format,...) {
    NcSysSection *s=nc_sys_sections+section;
    if (nc_sys_failed) return;
    if (s->count==s->room) {
        int room=s->room+16;
        char **lines=realloc(s->lines,(size_t)room*sizeof *lines);
        if (!lines) { nc_sys_failed=1; return; }
        s->lines=lines;
        s->room=room;
    }
    va_list args;
    va_start(args,format);
    int n=vsnprintf(NULL,0,format,args);
    va_end(args);
    char *line=n>0?malloc((size_t)n+1):NULL;
    if (!line) { nc_sys_failed=1; return; }
    va_start(args,format);
    vsnprintf(line,(size_t)n+1,format,args);
    va_end(args);
    nc_sys_clean(line);
    s->lines[s->count++]=line;
}

#if defined(__linux__) || defined(__ANDROID__) || defined(__APPLE__) || defined(_WIN32) || defined(__wasi__)
static void nc_sys_uptime(long t) {
    if (t>=0) nc_sys_add(NC_SYS_OS,"Без перезагрузки %ld д %02ld:%02ld:%02ld",t/86400,t/3600%24,t/60%60,t%60);
}
static void nc_sys_size(int section,const char *label,double bytes) {
    static const char *const units[]={"Б","КиБ","МиБ","ГиБ","ТиБ","ПиБ","ЭиБ"};
    int u=0;
    while (bytes>=1024 && u<6) { bytes/=1024; u++; }
    nc_sys_add(section,"%s %.*f %s",label,u && bytes<100,bytes,units[u]);
}

/* df uses f_bavail, not f_bfree, for space available to the caller. Its
   use percentage excludes blocks reserved by the filesystem and rounds up. */
static void nc_sys_volume(double unit,double blocks,double free_blocks,double avail) {
    double used=blocks>=free_blocks?blocks-free_blocks:0;
    if (avail<0 || avail>free_blocks) avail=0;
    double total=used+avail;
    int pct=total>0?(int)(100*used/total):0;
    if (pct*total<100*used) pct++;
    nc_sys_size(NC_SYS_DISKS,"Всего",unit*blocks);
    char label[64];
    snprintf(label,sizeof label,"Занято %d%% ·",pct);
    nc_sys_size(NC_SYS_DISKS,label,unit*used);
    nc_sys_size(NC_SYS_DISKS,"Доступно",unit*avail);
}

#endif
#if defined(__wasi__)
#include <sysinfo_wasi.h>
#elif defined(__linux__) || defined(__ANDROID__)
#include <dirent.h>
#include <sys/stat.h>
#include <sys/statvfs.h>
#include <sys/sysinfo.h>
#include <sys/utsname.h>
#include <sys/resource.h>
#include <unistd.h>
#ifndef __ANDROID__
#include <mntent.h>
#elif defined(__BIONIC__)
#include <sys/system_properties.h>
#endif
#if defined(NC_GUI) && defined(__ANDROID__)
#include "port_machine.h"
#endif

static void nc_sys_usage(const struct statvfs *fs) {
    nc_sys_volume(fs->f_frsize?fs->f_frsize:fs->f_bsize,fs->f_blocks,fs->f_bfree,fs->f_bavail);
}

typedef struct { dev_t *id; size_t count; } NcSysMounts;
static void nc_sys_disk(NcSysMounts *seen,const char *path,const char *type) {
    struct stat st;
    struct statvfs fs;
    if (!path || *path!='/' || stat(path,&st) || !S_ISDIR(st.st_mode)) return;
    for (size_t i=0;i<seen->count;i++) if (seen->id[i]==st.st_dev) return;
    if (statvfs(path,&fs) || !fs.f_blocks) return;
    dev_t *ids=realloc(seen->id,(seen->count+1)*sizeof *ids);
    if (!ids) { nc_sys_failed=1; return; }
    seen->id=ids;
    ids[seen->count++]=st.st_dev;
    nc_sys_add(NC_SYS_DISKS,"%s · %s%s",path,type,(fs.f_flag&ST_RDONLY)?" · только чтение":"");
    nc_sys_usage(&fs);
}

static void nc_sys_disks(void) {
    NcSysMounts seen={0};
#ifdef __ANDROID__
    /* The system mount table also contains private app binds and hundreds
       of APEX images. Ask for data and shared volumes visible to this app. */
    nc_sys_disk(&seen,"/data","данные");
    nc_sys_disk(&seen,getenv("HOME"),"данные приложения");
#ifdef NC_GUI
    /* StorageManager also knows removable cards on devices that cannot
       list /storage. Reuse the last Roots snapshot on the UI thread. */
    cJSON *volume;
    cJSON_ArrayForEach(volume,nr_local) {
        const char *path=nm_string(volume,"local");
        if (path && !strncmp(path,"/storage/",9) && cJSON_HasObjectItem(volume,"volume"))
            nc_sys_disk(&seen,path,"накопитель");
    }
#endif
    nc_sys_disk(&seen,getenv("EXTERNAL_STORAGE"),"общее хранилище");
    nc_sys_disk(&seen,"/sdcard","общее хранилище");
    DIR *dir=opendir("/storage");
    if (dir) {
        struct dirent *ent;
        while ((ent=readdir(dir))) {
            const char *name=ent->d_name;
            if (*name=='.' || !strcmp(name,"emulated") || !strcmp(name,"self")) continue;
            char path[512];
            int n=snprintf(path,sizeof path,"/storage/%s",name);
            if (n>0 && (size_t)n<sizeof path) nc_sys_disk(&seen,path,"накопитель");
        }
        closedir(dir);
    }
    nc_sys_disk(&seen,"/","система");
#else
    /* Do not wake an automounter, access remote shares or display mount
       options. Bind aliases of one device are counted once. */
    FILE *mounts=setmntent("/proc/self/mounts","r");
    if (mounts) {
        struct mntent entry;
        char buf[16384];
        while (getmntent_r(mounts,&entry,buf,sizeof buf)) {
            const char *path=entry.mnt_dir,*type=entry.mnt_type;
            if (!strncmp(path,"/proc/",6) || !strncmp(path,"/sys/",5) ||
                !strncmp(path,"/snap/",6) || !strncmp(path,"/var/lib/docker/",16)) continue;
            if (strcmp(path,"/") && strncmp(entry.mnt_fsname,"/dev/",5) &&
                strcmp(type,"tmpfs") && strcmp(type,"overlay") && strcmp(type,"zfs")) continue;
            if (!strcmp(type,"autofs") || !strncmp(type,"nfs",3) || !strcmp(type,"cifs")) continue;
            nc_sys_disk(&seen,path,type);
        }
        endmntent(mounts);
    }
    if (!seen.count) nc_sys_disk(&seen,"/","корневая система");
#endif
    free(seen.id);
}

/* Read only named, public fields. A denied /proc or /sys file is normal on
   Android. Do not fall back to dumping command lines or system properties. */
static int nc_sys_value(const char *path,const char *key,char *dst,size_t size) {
    FILE *f=fopen(path,"r");
    if (!f) return 0;
    size_t n=strlen(key);
    int ok=0;
    while (fgets(dst,(int)size,f)) {
        if (strncmp(dst,key,n)) continue;
        char *s=dst+n;
        s+=strspn(s," \t");
        if (n && *s!=':' && *s!='=') continue;
        if (n) s++;
        s+=strspn(s," \t\"");
        s[strcspn(s,"\n\r\"")]=0;
        if (!*s) continue;
        memmove(dst,s,strlen(s)+1);
        ok=1;
        break;
    }
    fclose(f);
    return ok;
}
static void nc_sys_field(int section,const char *label,const char *path,const char *key) {
    char value[512];
    if (nc_sys_value(path,key,value,sizeof value)) nc_sys_add(section,"%s %s",label,value);
}
static double nc_sys_kib(int section,const char *label,const char *path,const char *key) {
    char value[128];
    if (!nc_sys_value(path,key,value,sizeof value)) return -1;
    double bytes=1024.0*strtoull(value,NULL,10);
    nc_sys_size(section,label,bytes);
    return bytes;
}
#if defined(__ANDROID__) && defined(__BIONIC__)
static void nc_sys_property(int section,const char *label,const char *name) {
    char value[PROP_VALUE_MAX];
    if (__system_property_get(name,value)>0) nc_sys_add(section,"%s %s",label,value);
}
#endif

static void nc_sys_memory(const struct sysinfo *info) {
    const char *path="/proc/meminfo";
    double total,swap,free_swap;
    if (info) {
        total=info->totalram*(double)info->mem_unit;
        nc_sys_size(NC_SYS_MEMORY,"Всего",total);
    } else total=nc_sys_kib(NC_SYS_MEMORY,"Всего",path,"MemTotal");
    double available=nc_sys_kib(NC_SYS_MEMORY,"Доступно",path,"MemAvailable");
    if (available>=0 && available<=total) nc_sys_size(NC_SYS_MEMORY,"Занято",total-available);
    if (info) nc_sys_size(NC_SYS_MEMORY,"Свободно",info->freeram*(double)info->mem_unit);
    else nc_sys_kib(NC_SYS_MEMORY,"Свободно",path,"MemFree");
    nc_sys_kib(NC_SYS_MEMORY,"Буферы",path,"Buffers");
    nc_sys_kib(NC_SYS_MEMORY,"Кэш",path,"Cached");
    nc_sys_kib(NC_SYS_MEMORY,"Разделяемая память",path,"Shmem");
    if (info) {
        swap=info->totalswap*(double)info->mem_unit;
        free_swap=info->freeswap*(double)info->mem_unit;
        nc_sys_size(NC_SYS_MEMORY,"Swap всего",swap);
        nc_sys_size(NC_SYS_MEMORY,"Swap свободно",free_swap);
    } else {
        swap=nc_sys_kib(NC_SYS_MEMORY,"Swap всего",path,"SwapTotal");
        free_swap=nc_sys_kib(NC_SYS_MEMORY,"Swap свободно",path,"SwapFree");
    }
    if (free_swap>=0 && free_swap<=swap) nc_sys_size(NC_SYS_MEMORY,"Swap занято",swap-free_swap);
}
static void nc_sys_linux(void) {
    struct sysinfo info;
    int have_info=sysinfo(&info)==0;
    nc_sys_disks();
    nc_sys_memory(have_info?&info:NULL);
    nc_sys_field(NC_SYS_CPU,"Модель","/proc/cpuinfo","model name");
    nc_sys_field(NC_SYS_CPU,"Платформа","/proc/cpuinfo","Hardware");
    if (have_info) nc_sys_add(NC_SYS_CPU,"Нагрузка за 1, 5, 15 мин %.2f / %.2f / %.2f",
        info.loads[0]/65536.,info.loads[1]/65536.,info.loads[2]/65536.);
#ifdef __ANDROID__
#ifdef __BIONIC__
    nc_sys_property(NC_SYS_OS,"Android","ro.build.version.release");
    nc_sys_property(NC_SYS_OS,"API","ro.build.version.sdk");
    nc_sys_property(NC_SYS_DEVICE,"Производитель","ro.product.manufacturer");
    nc_sys_property(NC_SYS_DEVICE,"Модель","ro.product.model");
    nc_sys_property(NC_SYS_CPU,"SoC","ro.soc.model");
#endif
#else
    nc_sys_field(NC_SYS_OS,"ОС","/etc/os-release","PRETTY_NAME");
    nc_sys_field(NC_SYS_DEVICE,"Производитель","/sys/class/dmi/id/sys_vendor","");
    nc_sys_field(NC_SYS_DEVICE,"Модель","/sys/class/dmi/id/product_name","");
#endif
    if (have_info) nc_sys_uptime((long)info.uptime);
    nc_sys_field(NC_SYS_PROCESS,"Потоков","/proc/self/status","Threads");
    nc_sys_kib(NC_SYS_PROCESS,"Резидентная память","/proc/self/status","VmRSS");
    nc_sys_kib(NC_SYS_PROCESS,"Виртуальная память","/proc/self/status","VmSize");
    nc_sys_kib(NC_SYS_PROCESS,"Выгружено в swap","/proc/self/status","VmSwap");
}
#elif defined(__APPLE__)
#include <mach/mach.h>
#include <sys/mount.h>
#include <sys/resource.h>
#include <sys/sysctl.h>
#include <sys/utsname.h>
#include <unistd.h>
#include <time.h>

static void nc_sys_mac_text(int section,const char *label,const char *key) {
    char value[256]={0};
    size_t n=sizeof value;
    if (!sysctlbyname(key,value,&n,NULL,0) && *value)
        nc_sys_add(section,"%s %.*s",label,(int)n,value);
}
static void nc_sys_mac(void) {
    struct statfs *fs=NULL;
    int count=getmntinfo_r_np(&fs,MNT_NOWAIT);
    for (int i=0;i<count;i++) {
        struct statfs *d=fs+i;
        if (!d->f_blocks || !(d->f_flags&MNT_LOCAL) || d->f_flags&MNT_DONTBROWSE ||
            !strcmp(d->f_fstypename,"devfs") || !strncmp(d->f_mntonname,"/System/Volumes/",16)) continue;
        nc_sys_add(NC_SYS_DISKS,"%s · %s%s",d->f_mntonname,d->f_fstypename,
            d->f_flags&MNT_RDONLY?" · только чтение":"");
        nc_sys_volume(d->f_bsize,d->f_blocks,d->f_bfree,d->f_bavail);
    }
    free(fs);
    uint64_t total=0;
    size_t n=sizeof total;
    if (!sysctlbyname("hw.memsize",&total,&n,NULL,0)) nc_sys_size(NC_SYS_MEMORY,"Всего",total);
    mach_port_t host=mach_host_self();
    vm_statistics64_data_t vm;
    mach_msg_type_number_t size=HOST_VM_INFO64_COUNT;
    long page=sysconf(_SC_PAGESIZE);
    if (page>0 && host_statistics64(host,HOST_VM_INFO64,(host_info64_t)&vm,&size)==KERN_SUCCESS) {
        nc_sys_size(NC_SYS_MEMORY,"Свободно",vm.free_count*(double)page);
        nc_sys_size(NC_SYS_MEMORY,"Активно",vm.active_count*(double)page);
        nc_sys_size(NC_SYS_MEMORY,"Неактивно",vm.inactive_count*(double)page);
        nc_sys_size(NC_SYS_MEMORY,"Закреплено",vm.wire_count*(double)page);
        nc_sys_size(NC_SYS_MEMORY,"Сжато",vm.compressor_page_count*(double)page);
    }
    mach_port_deallocate(mach_task_self(),host);
    struct xsw_usage swap;
    n=sizeof swap;
    if (!sysctlbyname("vm.swapusage",&swap,&n,NULL,0)) {
        nc_sys_size(NC_SYS_MEMORY,"Swap всего",swap.xsu_total);
        nc_sys_size(NC_SYS_MEMORY,"Swap занято",swap.xsu_used);
        nc_sys_size(NC_SYS_MEMORY,"Swap свободно",swap.xsu_avail);
    }
    nc_sys_mac_text(NC_SYS_CPU,"Модель","machdep.cpu.brand_string");
    int cores=0;
    n=sizeof cores;
    if (!sysctlbyname("hw.physicalcpu",&cores,&n,NULL,0)) nc_sys_add(NC_SYS_CPU,"Физических ядер %d",cores);
    double loads[3];
    if (getloadavg(loads,3)==3)
        nc_sys_add(NC_SYS_CPU,"Нагрузка за 1, 5, 15 мин %.2f / %.2f / %.2f",loads[0],loads[1],loads[2]);
    nc_sys_mac_text(NC_SYS_OS,"macOS","kern.osproductversion");
    struct timeval boot;
    n=sizeof boot;
    if (!sysctlbyname("kern.boottime",&boot,&n,NULL,0)) nc_sys_uptime((long)(time(NULL)-boot.tv_sec));
    mach_task_basic_info_data_t task;
    size=MACH_TASK_BASIC_INFO_COUNT;
    if (task_info(mach_task_self(),MACH_TASK_BASIC_INFO,(task_info_t)&task,&size)==KERN_SUCCESS) {
        nc_sys_size(NC_SYS_PROCESS,"Резидентная память",task.resident_size);
        nc_sys_size(NC_SYS_PROCESS,"Виртуальная память",task.virtual_size);
    }
    nc_sys_mac_text(NC_SYS_DEVICE,"Модель","hw.model");
}
#elif defined(_WIN32)
#include <windows.h>
#include <psapi.h>

/* Older NT releases lack the 64-bit APIs. Resolve optional functions at
   runtime and use the original Win32 counters where those are all we have. */
static void nc_sys_win_disks(HMODULE kernel) {
    typedef BOOL (WINAPI *Space)(LPCWSTR,PULARGE_INTEGER,PULARGE_INTEGER,PULARGE_INTEGER);
    typedef BOOL (WINAPI *Errors)(DWORD,LPDWORD);
    Space space=(Space)(void *)GetProcAddress(kernel,"GetDiskFreeSpaceExW");
    Errors errors=(Errors)(void *)GetProcAddress(kernel,"SetThreadErrorMode");
    DWORD previous=0,mask=GetLogicalDrives();
    int quiet=errors && errors(SEM_FAILCRITICALERRORS,&previous);
    for (int i=0;i<26;i++) {
        if (!(mask&(1u<<i))) continue;
        WCHAR root[]=L"A:\\";
        root[0]=(WCHAR)('A'+i);
        UINT type=GetDriveTypeW(root);
        if (type!=DRIVE_FIXED && type!=DRIVE_RAMDISK &&
            !(quiet && (type==DRIVE_REMOVABLE || type==DRIVE_CDROM))) continue;
        ULARGE_INTEGER avail,total,unused;
        if (space && space(root,&avail,&total,&unused)) {
            nc_sys_add(NC_SYS_DISKS,"%c:\\",'A'+i);
            /* The quota-aware total and available fields refer to this user. */
            nc_sys_volume(1,total.QuadPart,avail.QuadPart,avail.QuadPart);
        } else {
            DWORD sectors,bytes,free_clusters,all;
            if (!GetDiskFreeSpaceW(root,&sectors,&bytes,&free_clusters,&all)) continue;
            nc_sys_add(NC_SYS_DISKS,"%c:\\",'A'+i);
            nc_sys_volume((double)sectors*bytes,all,free_clusters,free_clusters);
        }
    }
    if (quiet) errors(previous,NULL);
}
static BOOL CALLBACK nc_sys_page_file(void *ctx,PENUM_PAGE_FILE_INFORMATION file,LPCWSTR name) {
    double *sum=(double *)ctx;
    (void)name;
    sum[0]+=file->TotalSize;
    sum[1]+=file->TotalInUse;
    return TRUE;
}
static void nc_sys_win(void) {
    typedef BOOL (WINAPI *Memory)(LPMEMORYSTATUSEX);
    typedef ULONGLONG (WINAPI *Ticks)(void);
    typedef LONG (WINAPI *Version)(OSVERSIONINFOW *);
    typedef BOOL (WINAPI *Counters)(HANDLE,PPROCESS_MEMORY_COUNTERS,DWORD);
    /* Some 32-bit MinGW headers omit CALLBACK on the PSAPI typedef. */
    typedef BOOL (CALLBACK *PageCallback)(LPVOID,PENUM_PAGE_FILE_INFORMATION,LPCWSTR);
    typedef BOOL (WINAPI *PageFiles)(PageCallback,LPVOID);
    typedef BOOL (WINAPI *Power)(LPSYSTEM_POWER_STATUS);
    HMODULE kernel=GetModuleHandleW(L"kernel32.dll");
    Memory memory=(Memory)(void *)GetProcAddress(kernel,"GlobalMemoryStatusEx");
    Ticks ticks=(Ticks)(void *)GetProcAddress(kernel,"GetTickCount64");
    Version version=(Version)(void *)GetProcAddress(GetModuleHandleW(L"ntdll.dll"),"RtlGetVersion");
    Counters stats=(Counters)(void *)GetProcAddress(kernel,"K32GetProcessMemoryInfo");
    PageFiles pages=(PageFiles)(void *)GetProcAddress(kernel,"K32EnumPageFilesW");
    Power power=(Power)(void *)GetProcAddress(kernel,"GetSystemPowerStatus");
    nc_sys_win_disks(kernel);
    SYSTEM_INFO info;
    GetSystemInfo(&info);
    MEMORYSTATUSEX mem={0};
    mem.dwLength=sizeof mem;
    if (!memory || !memory(&mem)) {
        MEMORYSTATUS old={0};
        old.dwLength=sizeof old;
        GlobalMemoryStatus(&old);
        mem.ullTotalPhys=old.dwTotalPhys;
        mem.ullAvailPhys=old.dwAvailPhys;
    }
    nc_sys_size(NC_SYS_MEMORY,"Всего",mem.ullTotalPhys);
    nc_sys_size(NC_SYS_MEMORY,"Занято",mem.ullTotalPhys-mem.ullAvailPhys);
    nc_sys_size(NC_SYS_MEMORY,"Доступно",mem.ullAvailPhys);
    /* Commit limit includes RAM, so only report actual paging files as swap. */
    double sum[2]={0,0};
    if (pages && pages(nc_sys_page_file,sum)) {
        nc_sys_size(NC_SYS_MEMORY,"Swap всего",sum[0]*info.dwPageSize);
        nc_sys_size(NC_SYS_MEMORY,"Swap занято",sum[1]*info.dwPageSize);
    }
    const char *arch=NULL;
    switch (info.wProcessorArchitecture) {
        case 0: arch="x86"; break;
        case 5: arch="ARM"; break;
        case 6: arch="IA-64"; break;
        case 9: arch="x86-64"; break;
        case 12: arch="ARM64"; break;
    }
    if (arch) nc_sys_add(NC_SYS_CPU,"Архитектура %s",arch);
    nc_sys_add(NC_SYS_CPU,"Активных логических CPU %lu",(unsigned long)info.dwNumberOfProcessors);
    OSVERSIONINFOW os={0};
    os.dwOSVersionInfoSize=sizeof os;
    if (version && !version(&os)) nc_sys_add(NC_SYS_OS,"Windows NT %lu.%lu · сборка %lu",
        (unsigned long)os.dwMajorVersion,(unsigned long)os.dwMinorVersion,(unsigned long)os.dwBuildNumber);
    else nc_sys_add(NC_SYS_OS,"Windows");
    if (ticks) nc_sys_uptime((long)(ticks()/1000));
    else nc_sys_add(NC_SYS_OS,"Таймер NT %lu с (цикл 49,7 дня)",(unsigned long)GetTickCount()/1000);
    nc_sys_add(NC_SYS_PROCESS,"PID %lu",(unsigned long)GetCurrentProcessId());
    PROCESS_MEMORY_COUNTERS pm={0};
    pm.cb=sizeof pm;
    if (stats && stats(GetCurrentProcess(),&pm,sizeof pm)) {
        nc_sys_size(NC_SYS_PROCESS,"Рабочий набор",pm.WorkingSetSize);
        nc_sys_size(NC_SYS_PROCESS,"Пик памяти",pm.PeakWorkingSetSize);
    }
    nc_sys_size(NC_SYS_DEVICE,"Страница памяти",info.dwPageSize);
    SYSTEM_POWER_STATUS status;
    if (power && power(&status) && status.ACLineStatus<=1)
        nc_sys_add(NC_SYS_DEVICE,"Питание от %s",status.ACLineStatus?"сети":"батареи");
}
#endif

#if defined(__linux__) || defined(__ANDROID__) || defined(__APPLE__)
static void nc_sys_posix(void) {
    struct utsname u;
    if (uname(&u)==0) {
        nc_sys_add(NC_SYS_CPU,"Архитектура %s",u.machine);
        nc_sys_add(NC_SYS_OS,"Ядро %s %s",u.sysname,u.release);
    }
    long cpus=sysconf(_SC_NPROCESSORS_ONLN);
    if (cpus>0) nc_sys_add(NC_SYS_CPU,"Активных логических CPU %ld",cpus);
    nc_sys_add(NC_SYS_PROCESS,"PID %ld",(long)getpid());
    struct rusage r;
    if (!getrusage(RUSAGE_SELF,&r)) {
#ifdef __APPLE__
        nc_sys_size(NC_SYS_PROCESS,"Пик памяти",r.ru_maxrss);
#else
        nc_sys_size(NC_SYS_PROCESS,"Пик памяти",1024.0*r.ru_maxrss);
#endif
        nc_sys_add(NC_SYS_PROCESS,"Время CPU %.2f с",r.ru_utime.tv_sec+(double)r.ru_stime.tv_sec+
            (r.ru_utime.tv_usec+r.ru_stime.tv_usec)/1e6);
    }
    long page=sysconf(_SC_PAGESIZE);
    if (page>0) nc_sys_size(NC_SYS_DEVICE,"Страница памяти",(double)page);
}
#endif

#ifdef NC_GUI
#include <SDL3/SDL_power.h>
#include <SDL3/SDL_video.h>
static void nc_sys_display(void) {
    const SDL_DisplayMode *mode=SDL_GetCurrentDisplayMode(SDL_GetPrimaryDisplay());
    if (mode) {
        nc_sys_add(NC_SYS_DEVICE,"Экран %d × %d",mode->w,mode->h);
        if (mode->refresh_rate>0) nc_sys_add(NC_SYS_DEVICE,"Частота %.1f Гц",mode->refresh_rate);
    }
    int percent=-1;
    SDL_PowerState power=SDL_GetPowerInfo(NULL,&percent);
    if (percent>=0 && power>SDL_POWERSTATE_UNKNOWN && power!=SDL_POWERSTATE_NO_BATTERY)
        nc_sys_add(NC_SYS_DEVICE,"Аккумулятор %d%%%s",percent,
            power==SDL_POWERSTATE_CHARGING?" · заряжается":"");
}
#endif

static inline int nc_sys_refresh(void) {
    nc_sys_close();
#if defined(__wasi__)
    nc_sys_wasi();
#elif defined(__linux__) || defined(__ANDROID__)
    nc_sys_linux();
    nc_sys_posix();
#elif defined(__APPLE__)
    nc_sys_mac();
    nc_sys_posix();
#elif defined(_WIN32)
    nc_sys_win();
#endif
    nc_sys_add(NC_SYS_PROCESS,"Разрядность %d бит",(int)(sizeof(void *)*8));
#ifdef NC_GUI
    nc_sys_display();
#endif
    for (int i=0;i<NC_SYS_SECTIONS;i++)
        if (!nc_sys_sections[i].count) nc_sys_add(i,"Нет доступных данных");
    if (nc_sys_failed) { nc_sys_close(); return 0; }
    return 1;
}
#endif
