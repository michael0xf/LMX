#ifndef NC_WIN_ROOTS_H
#define NC_WIN_ROOTS_H

/* TinyCC has no knownfolders.h. Resolve the two Shell/COM calls at run
 * time so the Windows port keeps its existing import libraries. */
#ifndef LOAD_LIBRARY_SEARCH_SYSTEM32
#define LOAD_LIBRARY_SEARCH_SYSTEM32 0x00000800 /* absent from TinyCC's headers */
#endif
typedef HRESULT (WINAPI *NrKnownFolder)(const GUID *,DWORD,HANDLE,WCHAR **);
typedef void (WINAPI *NrFreeFolder)(void *);

static int nr_win_folder(cJSON *list,const WCHAR *folder) {
    char utf8[NM_PATH];
    CmdFsStat info;
    if (!folder || !nc_drive(folder[0]) || folder[1]!=':' || folder[2]!='\\') return 1;
    if (!WideCharToMultiByte(CP_UTF8,0x80,folder,-1,utf8,sizeof utf8,NULL,NULL)) return 1;
    char *path=nc_realpath(utf8,NULL);
    if (!path) return errno!=ENOMEM;
    int ok=1;
    /* nc_realpath is lexical. Check every component with the same
     * no-reparse walk used when entering a directory from a panel. */
    size_t n=strlen(path);
    if (n>3 && n<NM_PATH) {
        if (nc_folder_stat(path,&info)==0) ok=nr_add(list,path,NULL,0);
        else if (errno==ENOMEM || errno==EMFILE) ok=0;
    }
    free(path);
    return ok;
}

static int nr_discover(cJSON *list) {
    /* FOLDERID values also cover folders moved to another drive. */
    static const GUID ids[]={
        {0x5e6c858f,0x0e22,0x4760,{0x9a,0xfe,0xea,0x33,0x17,0xb6,0x71,0x73}}, /* Profile */
        {0xb4bfcc3a,0xdb2c,0x424c,{0xb0,0x29,0x7f,0xe9,0x9a,0x87,0xc6,0x41}}, /* Desktop */
        {0x374de290,0x123f,0x4565,{0x91,0x64,0x39,0xc4,0x92,0x5e,0x46,0x7b}}, /* Downloads */
        {0xfdd39ad0,0x238f,0x46af,{0xad,0xb4,0x6c,0x85,0x48,0x03,0x69,0xc7}}, /* Documents */
        {0x33e28130,0x4e1e,0x4676,{0x83,0x5a,0x98,0x39,0x5c,0x3b,0xc3,0xbb}}, /* Pictures */
        {0x4bd8d571,0x6d19,0x48d3,{0xbe,0x97,0x42,0x22,0x20,0x08,0x0e,0x43}}, /* Music */
        {0x18989b1d,0x99b5,0x455b,{0x84,0x1c,0xab,0x7c,0x74,0xe4,0xdd,0xfc}}, /* Videos */
        {0x1777f761,0x68ad,0x4d8a,{0x87,0xbd,0x30,0xb7,0x59,0xfa,0x33,0xdd}}, /* Favorites */
        {0xa52bba46,0xe9e1,0x435f,{0xb3,0xd9,0x28,0xda,0xa6,0x48,0xc0,0xf6}}  /* OneDrive */
    };
    /* A volume without a drive letter is reachable only by a device
     * path or a directory mount point (reparse), both outside port_files. */
    DWORD drives=GetLogicalDrives();
    if (!drives) return 0;
    for (int i=0;i<26;i++) if (drives&(1UL<<i)) {
        char name[]="A:",root[]="/A:/";
        name[0]=root[1]=(char)('A'+i);
        if (!nr_add(list,root,name,1)) return 0;
    }
    HMODULE shell=LoadLibraryExW(L"shell32.dll",NULL,LOAD_LIBRARY_SEARCH_SYSTEM32);
    HMODULE ole=LoadLibraryExW(L"ole32.dll",NULL,LOAD_LIBRARY_SEARCH_SYSTEM32);
    NrKnownFolder get=shell?(NrKnownFolder)GetProcAddress(shell,"SHGetKnownFolderPath"):NULL;
    NrFreeFolder release=ole?(NrFreeFolder)GetProcAddress(ole,"CoTaskMemFree"):NULL;
    int ok=1;
    for (size_t i=0;get && release && ok && i<sizeof ids/sizeof ids[0];i++) {
        WCHAR *folder=NULL;
        /* KF_FLAG_DONT_VERIFY leaves the access check to nc_folder_stat. */
        HRESULT hr=get(&ids[i],0x4000,NULL,&folder);
        if (SUCCEEDED(hr)) ok=nr_win_folder(list,folder);
        else if (hr==E_OUTOFMEMORY) ok=0;
        if (folder) release(folder);
    }
    if (ole) FreeLibrary(ole);
    if (shell) FreeLibrary(shell);
    return ok;
}
#endif
