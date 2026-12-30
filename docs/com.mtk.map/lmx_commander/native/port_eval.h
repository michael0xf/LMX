#ifndef NC_LINE_EVAL_H
#define NC_LINE_EVAL_H
#include <math.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <decNumber.h>
#ifdef _WIN32
#include <port_files.h>
#else
#include <unistd.h>
#endif

/* The panel persists data only. No saved instruction is executed on load.
   Names come from the LMX reader, values from the interpreter before Round. */
typedef struct {
    int side, used;
    char name[128][128], value[128][64], display[26000];
} NcVars;

static int nc_var_name(const char *name) {
    if (!*name || strlen(name)>=128 || (*name>='0' && *name<='9')) return 0;
    if (!strcmp(name,"pi") || !strcmp(name,"e") || !strcmp(name,"c")) return 0;
    for (const unsigned char *p=(const unsigned char *)name;*p;++p)
        if (*p<128 && !(*p>='a' && *p<='z') && !(*p>='A' && *p<='Z') &&
            !(*p>='0' && *p<='9') && *p!='_') return 0;
    return 1;
}
static int nc_var_find(NcVars *v,const char *key) {
    for (int i=0;i<v->used;i++) if (!strcmp(v->name[i],key)) return i;
    return v->used;
}

#ifdef _WIN32
static int nc_var_path(NcVars *v,WCHAR *path) {
    DWORD n=GetEnvironmentVariableW(L"USERPROFILE",path,4096);
    if (!n || n>=4000) return 0;
    wcscat(path,v->side ? L"\\.lmx-calculator-right.vars" : L"\\.lmx-calculator-left.vars");
    return 1;
}
#else
static int nc_var_path(NcVars *v,char *path) {
    const char *home=getenv("HOME");
    return home && *home=='/' && snprintf(path,4096,"%s/.lmx-calculator-%s.vars",home,
                                         v->side?"right":"left")<4096;
}
#endif
/* Use calculator.lmx declarations for the built-ins everywhere. */
static const char nc_var_constants[] =
    "pi :double 3.141592653589793\ne :double 2.718281828459045\nc :longlong 299792458";

/* Stage numeric records separately. Older ClearShell exports used name=value
   and the old per-panel cache used a tab. No instructions run on import. */
static int nc_var_read(NcVars *v,FILE *f,int group) {
    char line[512];
    int seen=0;
    while (fgets(line,sizeof line,f)) {
        if (!strchr(line,'\n') && !feof(f)) return 0;
        char *key=line+strspn(line," \t\r\n");
        if (!*key) continue;
        char *value=strchr(key,':'), *end;
        int legacy=!value;
        if (legacy) {
            value=strchr(key,group?'=':'\t');
            if (!value) return 0;
            *value++=0;
        } else {
            *value++=0;
            if (*value=='=') ++value;
            else if (!strncmp(value,"double ",7)) value+=7;
            else if (!strncmp(value,"longlong ",9)) value+=9;
            else return 0;
        }
        end=key+strlen(key);
        while (end>key && (end[-1]==' ' || end[-1]=='\t')) *--end=0;
        value+=strspn(value," \t");
        end=value+strlen(value);
        while (end>value && strchr(" \t\r\n",end[-1])) *--end=0;
        if (!*value || value[strspn(value,"0123456789.eE+-")] ||
            !isfinite(strtod(value,&end)) || *end) return 0;
        ++seen;
        if (group && (!strcmp(key,"pi") || !strcmp(key,"e") || !strcmp(key,"c"))) continue;
        if (!nc_var_name(key)) return 0;
        int i=nc_var_find(v,key);
        if (i>=128) return 0;
        if (legacy && group) {
            /* Accept decimal exponents and leading + from BigDecimal files. */
            snprintf(v->value[i],sizeof v->value[i],"%.17g",strtod(value,NULL));
        } else {
            if (strlen(value)>=sizeof v->value[i]) return 0;
            strcpy(v->value[i],value);
        }
        strcpy(v->name[i],key);
        if (i==v->used) v->used++;
    }
    return !ferror(f) && seen;
}
static NcVars *nc_var_load(int side) {
    NcVars *v=calloc(1,sizeof *v);
    if (!v) return NULL;
    v->side=side;
#ifdef _WIN32
    WCHAR path[4096];
    FILE *f=nc_var_path(v,path)?_wfopen(path,L"rb"):NULL;
#else
    char path[4096];
    FILE *f=nc_var_path(v,path)?fopen(path,"rb"):NULL;
#endif
    if (!f) return v;
    if (!nc_var_read(v,f,0)) v->used=0;
    fclose(f);
    return v;
}
static void nc_var_save(NcVars *v) {
#ifdef _WIN32
    WCHAR path[4096],temp[4128];
    if (!nc_var_path(v,path)) return;
    if (!v->used) {DeleteFileW(path);return;}
    wcscpy(temp,path);
    wcscat(temp,L".tmp");
    int fd=_wopen(temp,_O_CREAT|_O_EXCL|_O_WRONLY|_O_BINARY|_O_NOINHERIT,_S_IREAD|_S_IWRITE);
    if (fd<0) return;
    FILE *f=_fdopen(fd,"wb");
    if (!f) { _close(fd);DeleteFileW(temp);return; }
#else
    char path[4096],temp[4128];
    if (!nc_var_path(v,path)) return;
    if (!v->used) {remove(path);return;}
    snprintf(temp,sizeof temp,"%s.XXXXXX",path);
    int fd=mkstemp(temp);
    if (fd<0) return;
    FILE *f=fdopen(fd,"wb");
    if (!f) {close(fd);remove(temp);return;}
#endif
    for (int i=0;i<v->used;++i) fprintf(f,"%s := %s\n",v->name[i],v->value[i]);
    int bad=ferror(f);
    if (fclose(f)) bad=1;
#ifdef _WIN32
    if (bad || !MoveFileExW(temp,path,MOVEFILE_REPLACE_EXISTING)) DeleteFileW(temp);
#else
    if (bad || rename(temp,path)) remove(temp);
#endif
}
static char *nc_var_group(NcVars *v,const char *path,int save) {
    char file[8200];
    size_t n=strlen(path);
    if (!v || !n || n>8191) return "Проверьте имя файла";
    snprintf(file,sizeof file,"%s%s",path,n>=4 && !strcmp(path+n-4,".var")?"":".var");
#ifdef _WIN32
    /* A panel uses /C:/... . Walk the parent as Commander does, then
       open exactly one ordinary child. Never truncate an existing set. */
    for (char *p=file;*p;++p) if (*p=='\\') *p='/';
    char *leaf=strrchr(file,'/');
    if (!leaf || leaf==file || !leaf[1]) return "Проверьте имя файла";
    *leaf++=0;
    int parent=nc_openat(AT_FDCWD,file,O_DIRECTORY|O_RDONLY);
    if (parent<0) return "Не удалось открыть каталог";
    int fd=nc_openat(parent,leaf,save?O_WRONLY|O_CREAT|O_EXCL:O_RDONLY);
    nc_close(parent);
    FILE *f=fd<0?NULL:_fdopen(fd,save?"wb":"rb");
    if (!f && fd>=0) nc_close(fd);
#else
    FILE *f=fopen(file,save?"wbx":"rb");
#endif
    if (!f) return save?"Укажите новое имя файла":"Не удалось открыть файл";
    if (save) {
        fprintf(f,"%s\n",nc_var_constants);
        for (int i=0;i<v->used;i++) fprintf(f,"%s := %s\n",v->name[i],v->value[i]);
        int bad=ferror(f);
        if (fclose(f) || bad) return "Ошибка записи файла";
    } else {
        NcVars *next=calloc(1,sizeof *next);
        int ok=next && nc_var_read(next,f,1);
        fclose(f);
        if (!ok) { free(next);return "Ошибка в файле переменных"; }
        next->side=v->side;
        *v=*next;
        free(next);
        nc_var_save(v);
    }
    return NULL;
}
static char *nc_var_list(NcVars *v) {
    char *s=v->display;
    s+=sprintf(s,"%s",nc_var_constants);
    for (int i=0;i<v->used;i++) s+=sprintf(s,"\n%s := %s",v->name[i],v->value[i]);
    return v->display;
}
static void nc_var_clear(NcVars *v) {
    v->used=0;
    nc_var_save(v);
}

/* Create an activation with numeric places visible to LMX. In particular
   'x := x + 1' sees the previous value. Never split or rewrite the input. */
static char *nc_eval_source(NcVars *v,const char *library,const char *line,
                            const char *key,int declaration) {
    if (*key && (!nc_var_name(key) || nc_var_find(v,key)>=128)) return NULL;
    char *code=malloc(strlen(library)+strlen(line)+28000);
    if (!code) return NULL;
    char *s=code;
    s+=sprintf(s,"%s\n",library);
    for (int i=0;i<v->used;i++) {
        if (declaration && !strcmp(v->name[i],key)) continue;
        s+=sprintf(s,"%s :double %s\n",v->name[i],v->value[i]);
    }
    if (declaration) sprintf(s,"%s\nreturn: %s\n",line,key);
    else {
        if (*key && nc_var_find(v,key)==v->used) s+=sprintf(s,"%s :double 0.0\n",key);
        sprintf(s,"return: %s\n",line);
    }
    return code;
}

/* Decimal display is separate from the stored value. */
static int nc_eval_print(NcVars *v,const char *key,int places,char *out,int floating,
                         int negative,unsigned long long magnitude,int exponent,long double floated) {
    char original[64];
    if (floating==2) {
        if (!isfinite(floated) || !isfinite((double)floated)) return 1;
        snprintf(original,sizeof original,"%.17g",(double)floated);
    } else {
        snprintf(original,sizeof original,"%s%llue%d",negative && magnitude ? "-" : "",
                 magnitude,floating?exponent:0);
    }
    decContext context;
    decContextDefault(&context,DEC_INIT_BASE);
    context.digits=DECNUMDIGITS;
    context.traps=0;
    context.round=DEC_ROUND_HALF_UP;
    decNumber number,scale,rounded;
    decNumberFromString(&number,original,&context);
    if (!decNumberIsFinite(&number)) return 1;
    decNumberFromInt32(&scale,places==20?-20:-2);
    decNumberRescale(&rounded,&number,&scale,&context);
    decNumberToString(decNumberIsFinite(&rounded)?&rounded:&number,out);
    if (*key) {
        int i=nc_var_find(v,key);
        if (i>=128) return 1;
        strcpy(v->name[i],key);
        decNumberToString(&number,v->value[i]);
        if (i==v->used) v->used++;
        nc_var_save(v);
    }
    return 0;
}
#endif
