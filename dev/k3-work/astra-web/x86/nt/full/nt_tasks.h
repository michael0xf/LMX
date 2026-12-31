/* NT 4 has no Toolhelp. Decode only the common x86 prefix of each
   SystemProcessInformation record. The variable thread table follows it. */
typedef struct {
    ULONG next, threads;
    BYTE reserved[48];
    USHORT length, capacity;
    WCHAR *name;
    LONG priority;
    DWORD pid;
} NtProcessRow;
typedef char NtProcessOffset[offsetof(NtProcessRow,pid)==68 ? 1 : -1];

static void nt_task_list(void) {
    typedef LONG (NTAPI *Query)(ULONG,void *,ULONG,ULONG *);
    Query query=(Query)(void *)GetProcAddress(GetModuleHandleW(L"ntdll.dll"),"NtQuerySystemInformation");
    if (!query) return;
    for (ULONG size=65536;size<=32*1024*1024;size*=2) {
        BYTE *data=malloc(size);
        if (!data) return;
        ULONG used=0;
        LONG status=query(5,data,size,&used);
        if (status==(LONG)0xc0000004 || status==(LONG)0xc0000023) {
            free(data);
            continue;
        }
        if (!used) used=size;
        if (status>=0 && used<=size) {
            ULONG at=0;
            while (used-at>=sizeof(NtProcessRow)) {
                NtProcessRow *row=(NtProcessRow *)(data+at);
                uintptr_t offset=(uintptr_t)row->name-(uintptr_t)data;
                int valid=offset<used && !(offset%2) && !(row->length%2) &&
                    row->length<=row->capacity && row->length<=used-offset;
                if (!nc_task_record(row->pid,row->name,valid ? row->length/2 : 0,NULL)) break;
                if (row->next<sizeof *row || row->next>used-at || row->next%4) break;
                at+=row->next;
            }
        }
        free(data);
        return;
    }
}
