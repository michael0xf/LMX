/* The same CPU-only, offline smoke test runs both through the PE import
 * library and with the public archives linked directly into the executable. */
#include <stdio.h>
#include <string.h>
#include <io.h>
#include <windows.h>

static LONG WINAPI failure(EXCEPTION_POINTERS *error) {
    char file[MAX_PATH] = {0};
    MEMORY_BASIC_INFORMATION region;
    void *pc=error->ExceptionRecord->ExceptionAddress;
    if (VirtualQuery(pc,&region,sizeof region)) {
        GetModuleFileNameA((HMODULE)region.AllocationBase,file,sizeof file);
        fprintf(stderr,"Exception %08lx in %s at RVA 0x%lx\n",
           error->ExceptionRecord->ExceptionCode,file,(DWORD)pc-(DWORD)region.AllocationBase);
        fflush(stderr);
    }
    return EXCEPTION_EXECUTE_HANDLER;
}
typedef struct sqlite3 sqlite3;
extern int sqlite3_open(const char *, sqlite3 **);
extern int sqlite3_exec(sqlite3 *, const char *, int (*)(void *,int,char **,char **),void *,char **);
extern int sqlite3_close(sqlite3 *);
extern int sqlite3_libversion_number(void);
extern int LZ4_versionNumber(void);
extern unsigned ZSTD_versionNumber(void);
extern int mz_zip_validate_file_archive(const char *,unsigned,int *);
extern const char *lmx_postgresql_version(void);
extern const char *lmx_mongodb_version(void);
extern const char *lmx_mysql_version(void);
extern int PQlibVersion(void);
extern const char *trilogy_error(int);
extern const char *ncmpi_inq_libvers(void);
extern const char *curl_version(void);
extern void *kopen(const char *,int *);
extern int kclose(void *);
typedef struct ssl_method_st SSL_METHOD;
typedef struct ssl_ctx_st SSL_CTX;
extern const SSL_METHOD *TLS_client_method(void);
extern SSL_CTX *SSL_CTX_new(const SSL_METHOD *);
extern void SSL_CTX_free(SSL_CTX *);
extern unsigned long OpenSSL_version_num(void);

static int collect(void *result,int columns,char **values,char **names) {
    (void)names;
    *(int *)result = columns==1 && values[0] && !strcmp(values[0],"42");
    return 0;
}
#define CHECK(expr) do { if (!(expr)) { fprintf(stderr, "Failed: %s\n", #expr); return 1; } } while(0)
int main(void) {
    SetUnhandledExceptionFilter(failure);
    setvbuf(stdout,NULL,_IONBF,0);
    puts("Checking bindings");
#ifdef TEST_DLL
    HMODULE module=LoadLibraryA("lmx_full.dll");
    CHECK(module);
    FILE *api=fopen("check/exports.txt","r");
    CHECK(api);
    char name[1024];
    unsigned long count=0;
    while(fgets(name,sizeof name,api)) {
        name[strcspn(name,"\r\n")]=0;
        if (!GetProcAddress(module,name)) {
            fprintf(stderr,"Unresolved export %s\n",name);
            return 1;
        }
        ++count;
    }
    CHECK(!ferror(api) && fclose(api)==0);
    unsigned char *base=(unsigned char *)module;
    IMAGE_NT_HEADERS *nt=(IMAGE_NT_HEADERS *)(base+((IMAGE_DOS_HEADER *)base)->e_lfanew);
    DWORD exports=nt->OptionalHeader.DataDirectory[IMAGE_DIRECTORY_ENTRY_EXPORT].VirtualAddress;
    CHECK(exports && count && count==((IMAGE_EXPORT_DIRECTORY *)(base+exports))->NumberOfNames);
    CHECK(FreeLibrary(module));
    printf("Resolved all %lu named DLL exports\n",count);
#endif
    sqlite3 *db = NULL;
    int result=0, fd=-1, err=0;
    char signature[2];
    puts("Checking SQLite");
    CHECK(sqlite3_libversion_number() > 0);
    CHECK(sqlite3_open(":memory:", &db)==0);
    CHECK(sqlite3_exec(db,"select 6*7",collect,&result,NULL)==0 && result);
    CHECK(sqlite3_close(db)==0);
    puts("Checking LZ4 and Zstd");
    CHECK(LZ4_versionNumber()>0 && ZSTD_versionNumber()>0);
    puts("Checking miniz");
    CHECK(mz_zip_validate_file_archive("check/probe.zip",0,&err));
    puts("Checking Klib");
    void *file=kopen("check/probe.zip",&fd);
    CHECK(file && fd>=0 && _read(fd,signature,2)==2 && !memcmp(signature,"PK",2));
    CHECK(_close(fd)==0 && kclose(file)==0);
    puts("Checking OpenSSL");
    CHECK(OpenSSL_version_num()>0);
    puts("Checking TLS context");
    SSL_CTX *ssl=SSL_CTX_new(TLS_client_method());
    CHECK(ssl);
    puts("Checking TLS cleanup");
    SSL_CTX_free(ssl);
#ifdef LMX_TLS_CHECK
    extern int lmx_tls_check(void);
    CHECK(lmx_tls_check()==0);
    puts("TLS handshake and hostname rejection passed");
#endif
    puts("Checking curl");
    CHECK(strstr(curl_version(),"libcurl/")!=NULL);
    puts("Checking PostgreSQL and Trilogy");
    CHECK(PQlibVersion()>0 && !strcmp(trilogy_error(0),"TRILOGY_OK"));
    puts("Checking database clients");
    CHECK(*lmx_postgresql_version() && *lmx_mongodb_version() && *lmx_mysql_version());
    puts("Checking PnetCDF");
    CHECK(*ncmpi_inq_libvers());
    printf("Full PE32 OK: %s, %s, %s, %s, %s\n",lmx_postgresql_version(),
           lmx_mongodb_version(),lmx_mysql_version(),ncmpi_inq_libvers(),curl_version());
    return 0;
}
