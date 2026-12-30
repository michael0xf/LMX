/* Run only in the disposable guest FAT image created by check.sh. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <sched.h>
#include <sqlite3.h>
#include <navigator.h>
#include <sodium.h>
#include <port_db_rights.h>
#include <port_db_demo.h>

#define REQUIRE(expr) do { if (!(expr)) { \
    printf("Line %d failed: %s\n", __LINE__,#expr); exit(1); } } while (0)
static void query(sqlite3 *db,const char *sql)
{
    char *error=NULL;
    if (sqlite3_exec(db,sql,NULL,NULL,&error)!=SQLITE_OK) {
        printf("SQL error %s (%d) in %s\n",error,sqlite3_extended_errcode(db),sql);
        exit(1);
    }
}
static void cell(sqlite3 *db,const char *sql,const char *want)
{
    sqlite3_stmt *s=NULL;
    REQUIRE(sqlite3_prepare_v2(db,sql,-1,&s,NULL)==SQLITE_OK);
    REQUIRE(sqlite3_step(s)==SQLITE_ROW);
    REQUIRE(!strcmp((const char *)sqlite3_column_text(s,0),want));
    REQUIRE(sqlite3_finalize(s)==SQLITE_OK);
}
static void ready(void *nav)
{
    for (int i=0; i<1000 && lmnav_busy(nav); ++i) {
        sched_yield();
        int rc=lmnav_tick(nav);
        if (rc<0) printf("%s\n",lmnav_status(nav));
        REQUIRE(rc>=0);
    }
    REQUIRE(!lmnav_busy(nav));
}
extern int lmx_dos_random(void *,size_t);
static void profiles(void)
{
    char path[8192];
    sqlite3 *db=NULL;
    REQUIRE(nc_db_demo_path(path)==0 && !strcasecmp(path,"/dev/c/data/DEMO.DB"));
    REQUIRE(sqlite3_open(":memory:",&db)==SQLITE_OK);
    query(db,"CREATE TABLE demo(k TEXT)");
    REQUIRE(nc_db_demo_publish(db));
    REQUIRE(sqlite3_close(db)==SQLITE_OK);
    REQUIRE(nc_db_demo_path(path)==1 && nc_db_selected("/dev/c/data","DEMO.DB"));
    REQUIRE(!nc_db_ssh_path());
    REQUIRE(sqlite3_open("/dev/c/data/SSH.DB",&db)==SQLITE_OK);
    query(db,"CREATE TABLE profile(name TEXT); CREATE TABLE trusted(host TEXT)");
    REQUIRE(sqlite3_close(db)==SQLITE_OK);
    REQUIRE(nc_db_ssh_path() && !strcasecmp(nc_db_ssh_path(),"/dev/c/data/SSH.DB"));
    REQUIRE(nc_db_catalogue(2) && !strcasecmp(nc_db_catalogue(2),"/dev/c/LMX.DB"));
    REQUIRE(!nc_rights_ready() && !nc_db_catalogue(3));
    REQUIRE(!nc_rights_password(NULL,"test-only") && !nc_rights_ready());
    REQUIRE(!nc_db_catalogue(3));
    db=nc_rights_open(1);
    REQUIRE(db && nc_rights_finish(db,1));
    REQUIRE(nc_db_catalogue(3) && !strcasecmp(nc_db_catalogue(3),"/dev/c/data/RIGHTS.DB"));
    REQUIRE(!nc_rights_count());
    puts("8.3 profiles, catalogue, locked rights: PASS");
}
static void roles(void)
{
    /* Read from the actual FAT image while NOISE.SYS is measuring disk I/O.
       Failing to collect enough device bytes must fail this test. */
    unsigned char buf[512];
    int fd=open("DBTEST.EXE",O_RDONLY);
    REQUIRE(fd>=0);
    for (int i=0;i<360;i++) REQUIRE(read(fd,buf,sizeof buf)==sizeof buf);
    close(fd);
    REQUIRE(nc_rights_ready()==0);
    REQUIRE(nc_rights_password(NULL,"guest-fixture") && nc_rights_ready()==1);
    REQUIRE(!nc_rights_set("LMX","demo","table","user","reader",1,1,"other"));
    REQUIRE(!nc_rights_set("LMX","demo","table","user","reader",1,2,"guest-fixture"));
    REQUIRE(nc_rights_set("LMX","demo","table","user","reader",1,1,"guest-fixture"));
    REQUIRE(nc_rights_count()==1 && !strcmp(nc_rights_field(0,4),"reader"));
    REQUIRE(nc_rights_revoke(nc_rights_field(0,8),"guest-fixture"));
    REQUIRE(nc_rights_count()==1 && !strcmp(nc_rights_field(0,7),"отозвано"));
    REQUIRE(nc_rights_password("guest-fixture","second-fixture"));
    REQUIRE(nc_rights_verify("second-fixture"));
    puts("RANDOM$, Argon2id, grant, revoke, rotation: PASS");
}
int main(int argc,char **argv)
{
    setbuf(stdout,NULL);
    if (argc==2 && !strcmp(argv[1],"roles")) { roles(); return 0; }
    static const unsigned char digest[]={
        0xba,0x78,0x16,0xbf,0x8f,0x01,0xcf,0xea,0x41,0x41,0x40,0xde,0x5d,0xae,0x22,0x23,
        0xb0,0x03,0x61,0xa3,0x96,0x17,0x7a,0x9c,0xb4,0x10,0xff,0x61,0xf2,0x00,0x15,0xad};
    unsigned char hash[crypto_hash_sha256_BYTES];
    REQUIRE(crypto_hash_sha256(hash,(const unsigned char *)"abc",3)==0);
    REQUIRE(sizeof hash==sizeof digest && !memcmp(hash,digest,sizeof digest));
    /* An independent Ed25519 implementation signed the three bytes LMX. */
    unsigned char pk[32],sig[64];
    const char key[]="63711be97faccc94b891925e4b65a1c6a7e4223b2da2605e9ca813de29479d3b";
    const char signature[]="906906429afbdde5834a7fe88fbe37c26b4083d40db6b96ebebc4e65ce659043"
                           "ae3b6190e60b660b419ff263f30260a37ef6b5a11c9bcccb0ac9b3a92935c906";
    REQUIRE(!sodium_hex2bin(pk,32,key,64,NULL,NULL,NULL));
    REQUIRE(!sodium_hex2bin(sig,64,signature,128,NULL,NULL,NULL));
    REQUIRE(!crypto_sign_ed25519_verify_detached(sig,(const unsigned char *)"LMX",3,pk));
    REQUIRE(crypto_sign_ed25519_verify_detached(sig,(const unsigned char *)"ABC",3,pk)!=0);
    FILE *fake=fopen("RANDOM$","wb");
    REQUIRE(fake && fwrite(digest,1,sizeof digest,fake)==sizeof digest && !fclose(fake));
    REQUIRE(lmx_dos_random(hash,sizeof hash)<0 && sodium_init()<0);
    REQUIRE(!unlink("RANDOM$"));
    puts("SHA-256, Ed25519, refusal of fake entropy: PASS");
    profiles();
    sqlite3 *db=NULL, *peer=NULL;
    REQUIRE(sqlite3_open("demo.db",&db)==SQLITE_OK);
    query(db,"CREATE TABLE books(id INTEGER PRIMARY KEY,title TEXT);"
             "INSERT INTO books VALUES(1,'Алиса');");
    REQUIRE(sqlite3_open("DEMO.DB",&peer)==SQLITE_OK);
    query(db,"BEGIN IMMEDIATE; INSERT INTO books VALUES(2,'Don Quixote')");
    REQUIRE(sqlite3_exec(peer,"BEGIN IMMEDIATE",NULL,NULL,NULL)==SQLITE_BUSY);
    cell(peer,"SELECT count(*) FROM books","1");
    query(db,"ROLLBACK");
    REQUIRE(sqlite3_close(peer)==SQLITE_OK);
    REQUIRE(sqlite3_close(db)==SQLITE_OK);
    REQUIRE(sqlite3_open("DEMO.DB",&db)==SQLITE_OK);
    cell(db,"SELECT title FROM books","Алиса");
    cell(db,"PRAGMA integrity_check","ok");
    REQUIRE(sqlite3_close(db)==SQLITE_OK);
    puts("SQLite file, UTF-8, rollback, locks, reopen: PASS");
    void *nav=lmnav_create(NULL,NULL);
    REQUIRE(nav && lmnav_open(nav,"DEMO.DB"));
    ready(nav);
    REQUIRE(lmnav_count(nav)==1 && !lmnav_system(nav));
    REQUIRE(lmnav_enter(nav,0)); ready(nav);
    REQUIRE(lmnav_count(nav)==1 && lmnav_cols(nav)==2);
    REQUIRE(!strcmp(lmnav_text(nav,0,1),"Алиса"));
    lmnav_free(nav);
    nav=lmnav_create(NULL,NULL);
    REQUIRE(nav && lmnav_open(nav,"LMX.DB"));
    ready(nav);
    REQUIRE(lmnav_count(nav)>0 && lmnav_system(nav));
    REQUIRE(lmnav_readonly(nav,"SELECT * FROM method"));
    REQUIRE(lmnav_command_system(nav,"DELETE FROM method"));
    REQUIRE(!lmnav_command(nav,"DELETE FROM method"));
    lmnav_free(nav);
    puts("LMX DB tables, worker, system write guard: PASS");
    return 0;
}
