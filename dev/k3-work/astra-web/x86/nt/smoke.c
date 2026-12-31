/* Run on the guest from TEST. Never touch the user's files. */
#include <windows.h>
#include <stdio.h>
#include <wchar.h>
#include <string.h>
static int expected_collision, reported;
static int WINAPI test_box(HWND h, LPCWSTR text, LPCWSTR title, UINT flags)
{
    if ((flags & MB_TYPEMASK) == MB_YESNO) return expected_collision ? IDYES : IDNO;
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
        ReleaseDC(nt.hwnd,dc);
    }
    puts("GDI resize and paint: PASS");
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
    expected_collision=1;
    for (int key=20;key<=21;key++) {
        CHECK(!panel_action(key,0,1) && reported==key-19);
        FILE *fp=fopen("..\\DST\\VIEW.TXT","rb");
        char buf[7]={0};
        CHECK(fp && fread(buf,1,6,fp)==6 && !memcmp(buf,"KEEP\r\n",6));
        fclose(fp);
        CHECK(GetFileAttributesW(L"..\\SRC\\VIEW.TXT")!=INVALID_FILE_ATTRIBUTES);
        printf("F%d no overwrite: PASS\n",key-15);
    }
    panel_close();
    return 0;
}

int main(void)
{
    setvbuf(stdout,NULL,_IONBF,0);
    if (version() || graph_test() || viewer_test()) return 1;
    return 0;
}
