/* Request one host snapshot per Ctrl+L or F5. Keep presentation and units
   in the same Commander routines used by the native system panels. */
#include <cJSON.h>
__attribute__((import_module("lmx_posix"),import_name("snapshot")))
extern int nc_host_snapshot(char *buffer, int capacity);

static double nc_host_number(const cJSON *row, const char *key) {
    const cJSON *n=cJSON_GetObjectItemCaseSensitive(row,key);
    return cJSON_IsNumber(n)?n->valuedouble:-1;
}

static void nc_host_field(const cJSON *row,int section,const char *label,const char *key) {
    const char *text=cJSON_GetStringValue(cJSON_GetObjectItemCaseSensitive(row,key));
    if (text && *text) nc_sys_add(section,"%s %s",label,text);
}

static void nc_host_size(const cJSON *row,int section,const char *label,const char *key) {
    double size=nc_host_number(row,key);
    if (size>=0) nc_sys_size(section,label,size);
}

static void nc_sys_wasi(void) {
    int n=nc_host_snapshot(NULL,0);
    if (n<=0) { nc_sys_failed=1; return; }
    char *data=malloc((size_t)n);
    cJSON *row=data && nc_host_snapshot(data,n)==n?cJSON_Parse(data):NULL;
    free(data);
    if (!row) { nc_sys_failed=1; return; }
    cJSON *disk;
    cJSON_ArrayForEach(disk,cJSON_GetObjectItemCaseSensitive(row,"volumes")) {
        const char *path=cJSON_GetStringValue(cJSON_GetObjectItemCaseSensitive(disk,"path"));
        if (!path) continue;
        const char *type=cJSON_GetStringValue(cJSON_GetObjectItemCaseSensitive(disk,"type"));
        int ro=cJSON_IsTrue(cJSON_GetObjectItemCaseSensitive(disk,"readonly"));
        nc_sys_add(NC_SYS_DISKS,"%s%s%s%s",path,type?" · ":"",type?type:"",ro?" · только чтение":"");
        nc_sys_volume(nc_host_number(disk,"bsize"),nc_host_number(disk,"blocks"),
                      nc_host_number(disk,"bfree"),nc_host_number(disk,"bavail"));
    }
    nc_host_size(row,NC_SYS_MEMORY,"Всего","total");
    nc_host_size(row,NC_SYS_MEMORY,"Доступно","available");
    nc_host_size(row,NC_SYS_MEMORY,"Занято","used");
    nc_host_size(row,NC_SYS_MEMORY,"Свободно","free");
    nc_host_size(row,NC_SYS_MEMORY,"Буферы","Buffers");
    nc_host_size(row,NC_SYS_MEMORY,"Кэш","Cached");
    nc_host_size(row,NC_SYS_MEMORY,"Разделяемая память","Shmem");
    nc_host_size(row,NC_SYS_MEMORY,"Swap всего","SwapTotal");
    nc_host_size(row,NC_SYS_MEMORY,"Swap свободно","SwapFree");
    nc_host_size(row,NC_SYS_MEMORY,"Swap занято","swapUsed");
    nc_host_field(row,NC_SYS_CPU,"Модель","model");
    nc_host_field(row,NC_SYS_CPU,"Архитектура","arch");
    nc_sys_add(NC_SYS_CPU,"Активных логических CPU %d",(int)nc_host_number(row,"cpus"));
    nc_host_field(row,NC_SYS_CPU,"Нагрузка за 1, 5, 15 мин","load");
    nc_host_field(row,NC_SYS_OS,"ОС","os");
    nc_host_field(row,NC_SYS_OS,"Ядро","kernel");
    nc_sys_uptime((long)nc_host_number(row,"uptime"));
    nc_sys_add(NC_SYS_PROCESS,"PID %d",(int)nc_host_number(row,"pid"));
    nc_host_field(row,NC_SYS_PROCESS,"Потоков","threads");
    nc_host_size(row,NC_SYS_PROCESS,"Резидентная память","rss");
    nc_host_size(row,NC_SYS_PROCESS,"Виртуальная память","VmSize");
    nc_host_size(row,NC_SYS_PROCESS,"Выгружено в swap","VmSwap");
    nc_host_size(row,NC_SYS_PROCESS,"Пик памяти","peak");
    nc_sys_add(NC_SYS_PROCESS,"Время CPU %.2f с",nc_host_number(row,"cpu"));
    nc_host_field(row,NC_SYS_DEVICE,"Производитель","vendor");
    nc_host_field(row,NC_SYS_DEVICE,"Модель","product");
    nc_host_field(row,NC_SYS_DEVICE,"Среда","runtime");
    cJSON_Delete(row);
}
