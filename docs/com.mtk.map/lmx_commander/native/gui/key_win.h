#ifndef NC_KEY_WIN_H
#define NC_KEY_WIN_H
#ifndef WIN32_LEAN_AND_MEAN
#define WIN32_LEAN_AND_MEAN
#endif
#include <windows.h>
#ifndef LOCALE_SNAME
/* Older TinyCC headers predate Vista locale names. */
#define LOCALE_SNAME 0x0000005c
#endif
#ifndef MAPVK_VSC_TO_VK
/* the same headers hold no names of MapVirtualKey's modes */
#define MAPVK_VSC_TO_VK 1
#endif

/* Before Windows 10 1607 ToUnicodeEx can consume a pending dead key even
   when asked not to. Import languages only on those versions. */
static int nc_win_keymap_safe(void) {
    typedef LONG (WINAPI *VersionFn)(OSVERSIONINFOW *);
    HMODULE nt=GetModuleHandleW(L"ntdll.dll");
    VersionFn version=nt?(VersionFn)(void *)GetProcAddress(nt,"RtlGetVersion"):NULL;
    OSVERSIONINFOW os;
    memset(&os,0,sizeof os);
    os.dwOSVersionInfoSize=sizeof os;
    return version && version(&os)==0 && os.dwBuildNumber>=14393;
}
static void nc_win_fill(NcKeyMap *map,HKL layout) {
    /* PC set 1 scan codes. Do not use VkKeyScan on the active layout. */
    static const struct { UINT first; const char *keys; } rows[]={
        {0x02,"1234567890-="},{0x10,"qwertyuiop[]"},{0x1e,"asdfghjkl;'`"},
        {0x2b,"\\zxcvbnm,./"},{0x39," "}
    };
    BYTE state[256]={0};
    for (int level=0;level<4;++level) {
        state[VK_SHIFT]=(level&1)?0x80:0;
        state[VK_CONTROL]=state[VK_MENU]=(level&2)?0x80:0;
        for (size_t r=0;r<sizeof rows/sizeof rows[0];++r) {
            for (UINT i=0;rows[r].keys[i];++i) {
                UINT scan=rows[r].first+i;
                UINT vk=MapVirtualKeyExW(scan,MAPVK_VSC_TO_VK,layout);
                if (!vk) continue;
                WCHAR text[8]={0};
                int n=ToUnicodeEx(vk,scan,state,text,8,4,layout);
                uint32_t c=text[0];
                if (n==2 && c>=0xd800 && c<=0xdbff && text[1]>=0xdc00 && text[1]<=0xdfff)
                    c=0x10000+((c-0xd800)<<10)+(text[1]-0xdc00);
                else if (n!=1 && n!=-1) continue;
                if (c<32 || (c>=127 && c<160) || (c>=0xd800 && c<=0xdfff) || c==0xfffd) continue;
                nc_key_set(map,level,(unsigned char)rows[r].keys[i],c,n<0);
            }
        }
    }
}
static void nc_import_win(void) {
    int n=GetKeyboardLayoutList(0,NULL);
    if (n<=0) return;
    HKL *layouts=calloc((size_t)n,sizeof *layouts);
    if (!layouts) return;
    int count=GetKeyboardLayoutList(n,layouts);
    int safe=nc_win_keymap_safe();
    for (int i=0;i<count && i<n;++i) {
        char tag[96];
        LANGID language=LOWORD((ULONG_PTR)layouts[i]);
        if (!GetLocaleInfoA(MAKELCID(language,SORT_DEFAULT),LOCALE_SNAME,tag,sizeof tag)) continue;
        NcKeyMap *map=nc_add_layout(tag);
        if (map && safe) nc_win_fill(map,layouts[i]);
    }
    free(layouts);
}
#endif
