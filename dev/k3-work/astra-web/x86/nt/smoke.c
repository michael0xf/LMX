/* Run on the guest from TEST. Never touch the user's files. */
#include <windows.h>
#include <stdio.h>
#include <wchar.h>
#include <string.h>
static int allow_test_operation, reported;
static int WINAPI test_box(HWND h, LPCWSTR text, LPCWSTR title, UINT flags)
{
    if ((flags & MB_TYPEMASK) == MB_YESNO) return allow_test_operation ? IDYES : IDNO;
    ++reported;
    return IDOK;
}
#define MessageBoxW test_box
#include "panel_device.h"
#define CHECK(expr) do { if (!(expr)) { printf("FAIL line %d: %s (%lu)\n",__LINE__,#expr,GetLastError()); return 1; } } while (0)

static int version(void)
{
    OSVERSIONINFOA os = {sizeof(os)};
    CHECK(GetVersionExA(&os));
    printf("Windows %lu.%lu build %lu %s\n",os.dwMajorVersion,os.dwMinorVersion,
           os.dwBuildNumber,os.szCSDVersion);
    /* GetVersionEx reports "Service Pack 6" for both releases. */
    if (os.dwPlatformId==VER_PLATFORM_WIN32_NT && os.dwMajorVersion==4) {
        HKEY key;
        DWORD type=0, installed=0, n=sizeof(installed);
        LONG status=RegOpenKeyExA(HKEY_LOCAL_MACHINE,
            "SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Hotfix\\Q246009",
            0,KEY_QUERY_VALUE,&key);
        if (status==ERROR_SUCCESS) {
            status=RegQueryValueExA(key,"Installed",NULL,&type,(BYTE *)&installed,&n);
            RegCloseKey(key);
        }
        if (status==ERROR_SUCCESS && type==REG_DWORD && n==sizeof(installed) && installed==1)
            puts("NT 4.0 SP6a (Q246009): installed");
        else
            puts("NT 4.0 SP6a (Q246009): not confirmed");
    }
    char file[MAX_PATH];
    CHECK(GetModuleFileNameA(GetModuleHandleA("msvcrt.dll"),file,sizeof(file)));
    DWORD unused, size=GetFileVersionInfoSizeA(file,&unused);
    void *data=malloc(size);
    CHECK(size && data && GetFileVersionInfoA(file,0,size,data));
    VS_FIXEDFILEINFO *v;
    UINT bytes;
    CHECK(VerQueryValueA(data,"\\",(void **)&v,&bytes) && bytes>=sizeof(*v));
    printf("MSVCRT %u.%u.%u.%u\n",HIWORD(v->dwFileVersionMS),LOWORD(v->dwFileVersionMS),
           HIWORD(v->dwFileVersionLS),LOWORD(v->dwFileVersionLS));
    free(data);
    return 0;
}

static int graph_test(void)
{
    WCHAR cwd[MAX_PATH], path[MAX_PATH], line[]=L"lmx.exe";
    DWORD n=GetCurrentDirectoryW(MAX_PATH,cwd);
    CHECK(n && n<MAX_PATH && nt_join(path,cwd,L"\u0422\u0435\u0441\u0442"));
    CHECK(CreateDirectoryW(path,NULL));
    CHECK(CopyFileW(L"lmx.exe",L"\u0422\u0435\u0441\u0442\\lmx.exe",TRUE));
    CHECK(CopyFileW(L"lmx.lmx",L"\u0422\u0435\u0441\u0442\\lmx.lmx",TRUE));
    WCHAR app[MAX_PATH];
    CHECK(nt_join(app,path,L"lmx.exe"));
    STARTUPINFOW si={sizeof(si)};
    PROCESS_INFORMATION pi;
    CHECK(CreateProcessW(app,line,NULL,NULL,TRUE,0,NULL,path,&si,&pi));
    CloseHandle(pi.hThread);
    DWORD code;
    CHECK(WaitForSingleObject(pi.hProcess,180000)==WAIT_OBJECT_0);
    CHECK(GetExitCodeProcess(pi.hProcess,&code) && code==0);
    CloseHandle(pi.hProcess);
    CHECK(DeleteFileW(L"\u0422\u0435\u0441\u0442\\lmx.exe"));
    CHECK(DeleteFileW(L"\u0422\u0435\u0441\u0442\\lmx.lmx"));
    CHECK(RemoveDirectoryW(path));
    puts("Cyrillic EXE and graph: PASS");
    return 0;
}

static int viewer_test(void)
{
    CHECK(panel_open());
    RECT work, window;
    CHECK(SystemParametersInfoW(SPI_GETWORKAREA,0,&work,0) && GetWindowRect(nt.hwnd,&window));
    CHECK(window.left>=work.left && window.top>=work.top &&
          window.right<=work.right && window.bottom<=work.bottom);
    puts("GDI window inside desktop work area: PASS");
    CHECK(panel_list(0,-1)>0 && panel_list(1,-3)>0);
    panel_begin(0);
    panel_draw(0,0,0);
    panel_draw(1,0,0);
    for (int i=0;i<3;i++) {
        CHECK(MoveWindow(nt.hwnd,0,0,420+80*i,220+45*i,TRUE));
        panel_end();
        RECT rc;
        CHECK(GetClientRect(nt.hwnd,&rc) && rc.right==nt.width && rc.bottom==nt.height);
        HDC dc=GetDC(nt.hwnd);
        CHECK(dc && GetPixel(dc,5,nt.row+1)!=CLR_INVALID);
        HFONT old = SelectObject(dc,nt.font);
        int keys[] = {9,17,19,20,21,12,18};
        int width = nt.width/7 - 1;
        for (int j=0;j<7;j++) {
            const WCHAR *label = nt_label(dc,keys[j],width);
            SIZE size;
            CHECK(GetTextExtentPoint32W(dc,label,(int)wcslen(label),&size));
            CHECK(size.cx+6 <= width);
        }
        SelectObject(dc,old);
        ReleaseDC(nt.hwnd,dc);
    }
    puts("GDI resize and paint: PASS");
    puts("GDI button labels fit: PASS");
    CHECK(panel_list(0,-2)>0);
    wcscpy(nt.pane[1].path,nt.pane[0].path);
    for (int side=0;side<2;side++) {
        NtPane *p=&nt.pane[side];
        CHECK(panel_list(side,-1)>0);
        int i=0;
        while (i<p->count && _wcsicmp(p->entry[i].name,side?L"DST":L"SRC")) ++i;
        CHECK(i<p->count && panel_list(side,i)==2);
        CHECK(!_wcsicmp(p->entry[1].name,L"VIEW.TXT"));
    }
    CHECK(panel_action(19,0,1)==0 && nt.viewer);
    CHECK(wcsstr(nt.viewer,L"\u041f\u0440\u0438\u0432\u0435\u0442"));
    panel_end();
    nt_queue(11,-1,-1);
    CHECK(!nt.viewer && !reported);
    puts("UTF-8 F3: PASS");
    allow_test_operation=1;
    for (int key=20;key<=21;key++) {
        CHECK(!panel_action(key,0,1) && reported==key-19);
        FILE *fp=fopen("..\\DST\\VIEW.TXT","rb");
        char buf[7]={0};
        CHECK(fp && fread(buf,1,6,fp)==6 && !memcmp(buf,"KEEP\r\n",6));
        fclose(fp);
        CHECK(GetFileAttributesW(L"..\\SRC\\VIEW.TXT")!=INVALID_FILE_ATTRIBUTES);
        printf("F%d no overwrite: PASS\n",key-15);
    }
    /* Only move our new copy. Neither existing fixture is a move source. */
    CHECK(CreateDirectoryW(L"COPY.TMP",NULL));
    CHECK(CreateDirectoryW(L"MOVE.TMP",NULL));
    wcscpy(nt.pane[1].path,L"COPY.TMP");
    CHECK(panel_action(20,0,1)==1);
    CHECK(panel_list(1,-1)==2 && !_wcsicmp(nt.pane[1].entry[1].name,L"VIEW.TXT"));
    wcscpy(nt.pane[0].path,L"MOVE.TMP");
    CHECK(panel_action(21,1,1)==1);
    CHECK(RemoveDirectoryW(L"COPY.TMP"));
    CHECK(panel_list(0,-1)==2 && panel_action(19,0,1)==0 && nt.viewer);
    CHECK(wcsstr(nt.viewer,L"\u041f\u0440\u0438\u0432\u0435\u0442"));
    CHECK(DeleteFileW(L"MOVE.TMP\\VIEW.TXT") && RemoveDirectoryW(L"MOVE.TMP"));
    puts("F5 copy, F6 move and UTF-8 readback: PASS");
    panel_close();
    return 0;
}

int main(void)
{
    setvbuf(stdout,NULL,_IONBF,0);
    if (version() || graph_test() || viewer_test()) return 1;
    return 0;
}
