#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define FN(F,T) \
 extern T local_##F(const char *, char **, int) __asm__("_" #F); \
 extern __typeof__(&local_##F) imp_##F __asm__("__imp__" #F)
FN(strtoll, long long);
FN(strtoull, unsigned long long);
FN(strtoimax, long long);
FN(strtoumax, unsigned long long);
FN(_strtoi64, long long);
FN(_strtoui64, unsigned long long);
#define CHECK(fn,base,text,left,v,err) do{ \
 char *e=NULL;const char *s=(text); errno=0; \
 if((fn)(s,&e,base)!=(v) || errno!=(err) || e != s+strlen(s)-strlen(left)){ \
 printf("failure at %d %s: %s\n",__LINE__,#fn,s);return 1;} \
 ++count; }while(0)
#define COMMON(fn) \
 CHECK(fn,0,"-","-",0,0); \
 CHECK(fn,8," \tx"," \tx",0,0); \
 CHECK(fn,16,"0xG","xG",0,0); \
 CHECK(fn,0,"0xG","xG",0,0); \
 CHECK(fn,0,"0Xf:",":",15,0); \
 CHECK(fn,0,"  +0779","9",63,0); \
 CHECK(fn,10," \t\n\r\v\f+123x","x",123,0); \
 CHECK(fn,2,"11002","2",12,0); \
 CHECK(fn,36,"zz!","!",1295,0); \
 CHECK(fn,36,"Zz","",1295,0); \
 CHECK(fn,-1,"12","12",0,EINVAL); \
 CHECK(fn,1,"12","12",0,EINVAL); \
 CHECK(fn,37,"12","12",0,EINVAL)
#define SIGNED(fn) \
 COMMON(fn); \
 CHECK(fn,0," -0X8000000000000000g","g",LLONG_MIN,0); \
 CHECK(fn,10,"9223372036854775807","",LLONG_MAX,0); \
 CHECK(fn,10,"9223372036854775808","",LLONG_MAX,ERANGE); \
 CHECK(fn,10,"-9223372036854775808","",LLONG_MIN,0); \
 CHECK(fn,10,"-9223372036854775809000x","x",LLONG_MIN,ERANGE); \
 CHECK(fn,10,"1844674407370955161699?","?",LLONG_MAX,ERANGE)
#define UNSIGNED(fn) \
 COMMON(fn); \
 CHECK(fn,0,"-0Xffffffffffffffff","",1,0); \
 CHECK(fn,10,"-1","",ULLONG_MAX,0); \
 CHECK(fn,10,"18446744073709551615","",ULLONG_MAX,0); \
 CHECK(fn,10,"-18446744073709551616","",ULLONG_MAX,ERANGE); \
 CHECK(fn,0,"0x10000000000000000000g","g",ULLONG_MAX,ERANGE)
int main(void) {
 int count=0;
 SIGNED(local_strtoll);
 SIGNED(imp_strtoll);
 SIGNED(local_strtoimax);
 SIGNED(imp_strtoimax);
 SIGNED(local__strtoi64);
 SIGNED(imp__strtoi64);
 UNSIGNED(local_strtoull);
 UNSIGNED(imp_strtoull);
 UNSIGNED(local_strtoumax);
 UNSIGNED(imp_strtoumax);
 UNSIGNED(local__strtoui64);
 UNSIGNED(imp__strtoui64);
 if(local_strtoll("123",0,10)!=123) return 1;
 printf("%d checks passed\n",1+count);
 return 0;
}
