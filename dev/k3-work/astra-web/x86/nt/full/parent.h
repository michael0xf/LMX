/* Included after the native port's NT declarations. NT 4 and XP lack
   GetFinalPathNameByHandleW. Query the relative name of a pinned directory.
   nc_parent still re-opens its child and checks the volume and file ID. */
typedef struct { ULONG bytes; WCHAR name[32768]; } NtPath;

static int nt_name(HANDLE dir,NtPath *path){
    NcInfo query=NC_NT(NtQueryInformationFile,NcInfo);
    NcIos io;
    if(!query || query(dir,&io,path,sizeof *path,9)<0 || !path->bytes ||
       path->bytes%2 || path->bytes>=sizeof path->name || path->name[0]!=L'\\')
        return 0;
    path->name[path->bytes/2]=0;
    return 1;
}
static int nt_root(HANDLE dir){
    NtPath path;
    return nt_name(dir,&path) && path.bytes==2;
}
static DWORD WINAPI nt_final(HANDLE dir,WCHAR *out,DWORD capacity,DWORD flags){
    NtPath path;
    BY_HANDLE_FILE_INFORMATION info;
    WCHAR root[]=L"A:\\",drive=0;
    DWORD volumes=GetLogicalDrives();
    if(!nt_name(dir,&path) || !GetFileInformationByHandle(dir,&info)) goto fail;
    for(int i=0;i<26;i++){
        if(!(volumes&(1UL<<i))) continue;
        root[0]=L'A'+i;
        UINT kind=GetDriveTypeW(root);
        if(kind!=DRIVE_FIXED && kind!=DRIVE_RAMDISK) continue;
        DWORD serial;
        if(!GetVolumeInformationW(root,NULL,0,&serial,NULL,NULL,NULL,0) ||
           serial!=info.dwVolumeSerialNumber) continue;
        if(drive) goto fail;
        drive=root[0];
    }
    if(!drive) goto fail;
    DWORD length=6+path.bytes/2;
    if(capacity<=length) return length+1;
    memcpy(out,L"\\\\?\\A:",6*sizeof(WCHAR));
    out[4]=drive;
    memcpy(out+6,path.name,path.bytes+sizeof(WCHAR));
    return length;
fail:
    SetLastError(ERROR_NOT_SUPPORTED);
    return 0;
}
