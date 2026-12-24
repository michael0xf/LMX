#include <stdio.h>
#include "sqlite3.h"
static int row(void *p,int n,char **v,char **c){(void)p;for(int i=0;i<n;i++)printf("%s=%s ",c[i],v[i]?v[i]:"NULL");printf("\n");return 0;}
int main(int a,char **v){sqlite3 *d;char *e=0;remove(v[1]);if(sqlite3_open(v[1],&d))return 1;
if(sqlite3_exec(d,"create table t(a integer primary key,b text,c real);insert into t values(1,'one',1.5),(2,'two',2.25);",0,0,&e)){puts(e);return 2;}
sqlite3_close(d);if(sqlite3_open(v[1],&d))return 3;if(sqlite3_exec(d,"select a,b,c,sqlite_version() v,sqlite_threadsafe() from t",row,0,&e)&&sqlite3_exec(d,"select a,b,c,sqlite_version() v from t",row,0,&e)){puts(e);return 4;}
sqlite3_close(d);return 0;}
