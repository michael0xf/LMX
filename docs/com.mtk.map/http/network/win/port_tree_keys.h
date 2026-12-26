#ifndef LMX_WIN_TREE_KEYS_H
#define LMX_WIN_TREE_KEYS_H

/* Local Mix key storage. One opaque pointer per open directory.
   The caller supplies the 32-byte key and owns its lifetime. */
#include <windows.h>
#include <string.h>
#include <stdlib.h>

#ifdef __TINYC__
/* The compact WinAPI headers omit aclapi.h. SE_FILE_OBJECT = 1. */
__declspec(dllimport) DWORD WINAPI GetSecurityInfo(HANDLE, DWORD, SECURITY_INFORMATION,
    PSID *, PSID *, PACL *, PACL *, PSECURITY_DESCRIPTOR *);
#else
#include <aclapi.h>
#endif

typedef struct {
    HANDLE folder;
    DWORD user[(sizeof(TOKEN_USER) + SECURITY_MAX_SID_SIZE + 3) / 4];
    DWORD access[64];
    SECURITY_DESCRIPTOR sd;
} MixPinDir;

static PSID mix_pin_sid(MixPinDir *d) {
    return ((TOKEN_USER *)d->user)->User.Sid;
}

static int mix_pin_security(MixPinDir *d) {
    HANDLE token;
    DWORD needed;
    PACL acl = (PACL)d->access;
    if (!OpenProcessToken(GetCurrentProcess(), TOKEN_QUERY, &token)) return 0;
    BOOL ok = GetTokenInformation(token, TokenUser, d->user, sizeof d->user, &needed);
    CloseHandle(token);
    if (!ok || !IsValidSid(mix_pin_sid(d))) return 0;
    return InitializeAcl(acl, sizeof d->access, ACL_REVISION) &&
           AddAccessAllowedAce(acl, ACL_REVISION, FILE_ALL_ACCESS, mix_pin_sid(d)) &&
           InitializeSecurityDescriptor(&d->sd, SECURITY_DESCRIPTOR_REVISION) &&
           SetSecurityDescriptorOwner(&d->sd, mix_pin_sid(d), FALSE) &&
           SetSecurityDescriptorDacl(&d->sd, TRUE, acl, FALSE) &&
           SetSecurityDescriptorControl(&d->sd, SE_DACL_PROTECTED, SE_DACL_PROTECTED);
}

/* Check ownership and the entire DACL on the handles actually used for I/O.
   Disallow inherited entries, alternate object types and extra hard links. */
static int mix_pin_check(MixPinDir *d, HANDLE h, int folder) {
    BY_HANDLE_FILE_INFORMATION info;
    SECURITY_DESCRIPTOR_CONTROL control;
    PSECURITY_DESCRIPTOR sd = NULL;
    PSID owner = NULL;
    PACL acl = NULL;
    ACCESS_ALLOWED_ACE *entry;
    DWORD revision;
    if (GetFileType(h) != FILE_TYPE_DISK || !GetFileInformationByHandle(h, &info) ||
        (info.dwFileAttributes & FILE_ATTRIBUTE_REPARSE_POINT) ||
        !!(info.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) != folder ||
        (!folder && info.nNumberOfLinks != 1)) return 0;
    if (GetSecurityInfo(h, 1, OWNER_SECURITY_INFORMATION | DACL_SECURITY_INFORMATION,
                        &owner, NULL, &acl, NULL, &sd) != ERROR_SUCCESS) return 0;
    int ok = sd && owner && IsValidSid(owner) && EqualSid(owner, mix_pin_sid(d)) &&
             GetSecurityDescriptorControl(sd, &control, &revision) &&
             (control & SE_DACL_PROTECTED) && acl && IsValidAcl(acl) &&
             acl->AceCount == 1 && GetAce(acl, 0, (void **)&entry) &&
             entry->Header.AceType == ACCESS_ALLOWED_ACE_TYPE &&
             !entry->Header.AceFlags && entry->Mask == FILE_ALL_ACCESS &&
             IsValidSid(&entry->SidStart) && EqualSid(&entry->SidStart, owner);
    LocalFree(sd);
    return ok;
}

static void lmx_pins_close(void *opaque) {
    MixPinDir *d = opaque;
    if (!d) return;
    if (d->folder != INVALID_HANDLE_VALUE) CloseHandle(d->folder);
    free(d);
}

static void *lmx_pins_open(const char *path, int create) {
    WCHAR folder[MAX_PATH], drive[] = L"C:\\";
    DWORD flags;
    if (!path || MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, path, -1,
                                      folder, MAX_PATH) < 5 ||
        folder[1] != ':' || (folder[2] != '\\' && folder[2] != '/') || !folder[3])
        return NULL;
    drive[0] = folder[0];
    if (GetDriveTypeW(drive) != DRIVE_FIXED ||
        !GetVolumeInformationW(drive, NULL, 0, NULL, NULL, &flags, NULL, 0) ||
        !(flags & FILE_PERSISTENT_ACLS)) return NULL;
    MixPinDir *d = calloc(1, sizeof *d);
    if (!d) return NULL;
    d->folder = INVALID_HANDLE_VALUE;
    SECURITY_ATTRIBUTES sa = {sizeof sa, &d->sd, FALSE};
    if (!mix_pin_security(d) || (create && !CreateDirectoryW(folder, &sa))) goto error;
    d->folder = CreateFileW(folder, READ_CONTROL | FILE_READ_ATTRIBUTES | FILE_TRAVERSE,
        FILE_SHARE_READ | FILE_SHARE_WRITE, NULL, OPEN_EXISTING,
        FILE_FLAG_BACKUP_SEMANTICS | FILE_FLAG_OPEN_REPARSE_POINT, NULL);
    if (d->folder != INVALID_HANDLE_VALUE && mix_pin_check(d, d->folder, 1)) return d;
error:
    lmx_pins_close(d);
    return NULL;
}

/* NtCreateFile gives us a directory-relative open, like openat. The compact
   headers omit winternl.h. The object name is always a single component. */
typedef struct { USHORT length, maximum; WCHAR *text; } MixPinString;
typedef struct {
    ULONG size;
    HANDLE root;
    MixPinString *name;
    ULONG flags;
    void *security, *qos;
} MixPinObject;
typedef struct { void *status; ULONG_PTR info; } MixPinStatus;
typedef LONG (WINAPI *MixPinOpen)(HANDLE *, ACCESS_MASK, MixPinObject *,
    MixPinStatus *, LARGE_INTEGER *, ULONG, ULONG, ULONG, ULONG, void *, ULONG);

/* Use the same case-sensitive ASCII names as MixDirectory. Windows may
   match a differently cased filename, but the DPAPI slot must match exactly. */
static int mix_pin_name(const char *name) {
    if (name && !strcmp(name, "vault.key")) return 1;
    if (!name) return 0;
    if (!strcmp(name, "secret") || !strcmp(name, "public") || !strcmp(name, "candidate"))
        return 1;
    if (name[0] >= '1' && name[0] <= '5' && !strcmp(name + 1, ".pub")) return 1;
    if (strncmp(name, "to-", 3)) return 0;
    size_t n = strspn(name + 3, "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-");
    return n >= 1 && n <= 32 && !strcmp(name + 3 + n, ".pub");
}

static HANDLE mix_pin_file(MixPinDir *d, const char *name, int create) {
    WCHAR text[40];
    HANDLE h = NULL;
    MixPinStatus io;
    if (!d || !mix_pin_name(name) || !mix_pin_check(d, d->folder, 1)) return NULL;
    int n = MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, name, -1, text, 40);
    if (!n) return NULL;
    MixPinString leaf = {(USHORT)((n-1) * sizeof(WCHAR)), sizeof text, text};
    MixPinObject obj = {sizeof obj, d->folder, &leaf, 0x40 /* OBJ_CASE_INSENSITIVE */,
                        create ? &d->sd : NULL, NULL};
    MixPinOpen open_at = (MixPinOpen)GetProcAddress(GetModuleHandleW(L"ntdll.dll"),
                                                    "NtCreateFile");
    /* FILE_CREATE or FILE_OPEN, synchronous, non-directory, no reparse. */
    ACCESS_MASK access = create ? (FILE_GENERIC_WRITE | FILE_READ_ATTRIBUTES) : FILE_GENERIC_READ;
    if (!open_at || open_at(&h, access,
            &obj, &io, NULL, FILE_ATTRIBUTE_NORMAL, create ? 0 : FILE_SHARE_READ,
            create ? 2 : 1, 0x20 | 0x40 | 0x200000, NULL, 0) < 0) return NULL;
    if (mix_pin_check(d, h, 0)) return h;
    CloseHandle(h);
    return NULL;
}

typedef struct { DWORD size; BYTE *data; } MixPinBlob;
typedef BOOL (WINAPI *MixPinProtect)(MixPinBlob *, LPCWSTR, MixPinBlob *,
                                      void *, void *, DWORD, MixPinBlob *);
typedef BOOL (WINAPI *MixPinUnprotect)(MixPinBlob *, LPWSTR *, MixPinBlob *,
                                        void *, void *, DWORD, MixPinBlob *);

static int mix_pin_dpapi(int protect, const char *name, MixPinBlob *in, MixPinBlob *out) {
    /* LOAD_LIBRARY_SEARCH_SYSTEM32. DPAPI's optional entropy binds each
       blob to its slot. No UI, no machine scope, no plaintext fallback. */
    HMODULE dll = LoadLibraryExW(L"crypt32.dll", NULL, 0x800);
    MixPinBlob slot = {(DWORD)strlen(name), (BYTE *)name};
    int ok = 0;
    if (!dll) return 0;
    if (protect) {
        MixPinProtect seal = (MixPinProtect)GetProcAddress(dll, "CryptProtectData");
        ok = seal && seal(in, NULL, &slot, NULL, NULL, 1, out);
    } else {
        MixPinUnprotect open = (MixPinUnprotect)GetProcAddress(dll, "CryptUnprotectData");
        ok = open && open(in, NULL, &slot, NULL, NULL, 1, out);
    }
    FreeLibrary(dll);
    return ok;
}

static int lmx_pins_create(void *opaque, const char *name, const BYTE *data) {
    MixPinBlob in = {32, (BYTE *)data}, out = {0, NULL};
    DWORD written;
    if (!data || !mix_pin_name(name) || !mix_pin_dpapi(1, name, &in, &out)) return 0;
    HANDLE file = mix_pin_file(opaque, name, 1);
    int ok = file && out.size > 32 && out.size <= 4096 &&
             WriteFile(file, out.data, out.size, &written, NULL) &&
             written == out.size && FlushFileBuffers(file);
    LocalFree(out.data);
    if (file && !CloseHandle(file)) ok = 0;
    return ok;
}

static int lmx_pins_read(void *opaque, const char *name, BYTE *data) {
    BYTE packet[4097];
    MixPinBlob in = {0, packet}, out = {0, NULL};
    if (!data) return 0;
    memset(data, 0, 32);
    HANDLE file = mix_pin_file(opaque, name, 0);
    if (!file) return 0;
    int ok = ReadFile(file, packet, sizeof packet, &in.size, NULL);
    if (!CloseHandle(file) || !ok || in.size <= 32 || in.size >= sizeof packet ||
        !mix_pin_dpapi(0, name, &in, &out)) return 0;
    ok = out.size == 32;
    if (ok) memcpy(data, out.data, 32);
    volatile BYTE *clear = out.data;
    while (out.size) clear[--out.size] = 0;
    LocalFree(out.data);
    return ok;
}
#endif
