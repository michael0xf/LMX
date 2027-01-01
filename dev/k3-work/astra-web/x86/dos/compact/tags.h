#ifndef LMX_DOS_MODULE_TAGS_H
#define LMX_DOS_MODULE_TAGS_H

/* New installs need a short parent for nested SDK directories. Never
   shadow an existing installation, signed cache or lock. */
static int li_dos_root(char *out,const char *data)
{
    if (!li_join(out,data,"modules")) return 0;
    if (li_kind(out)) return 1;
    return li_join(out,data,"M");
}

/* Keep unambiguous lower-case short tags such as toy@1 in place.
   No encoded directory ever contains '@'. Check the exact tag before
   using any existing encoded directory, even for remove or install run. */
static int li_dos_short_tag(const char *tag)
{
    return !strpbrk(tag,"ABCDEFGHIJKLMNOPQRSTUVWXYZ") &&
           li_dos_component(tag,strlen(tag));
}

static int li_dos_module(char *path,const char *root,const char *tag)
{
    if (li_dos_short_tag(tag)) return li_join(path,root,tag);
    unsigned char digest[crypto_hash_sha256_BYTES];
    char hex[11],name[13],mark[LI_CAP];
    if (crypto_hash_sha256(digest,(const unsigned char *)tag,strlen(tag))) return 0;
    sodium_bin2hex(hex,sizeof hex,digest,5);
    snprintf(name,sizeof name,"M%.7s.%s",hex,hex+7);
    if (!li_join(path,root,name)) return 0;
    if (!li_kind(path)) return 1;
    if (!li_folder(path) || !li_join(mark,path,"LMXTAG.DAT")) return 0;
    char *saved=li_read(mark);
    int match=saved && !strcmp(saved,tag);
    free(saved);
    if (!match) fputs("Module directory belongs to another tag or has no matching receipt.\n",stderr);
    return match;
}

static int li_dos_mark(const char *dir,const char *name,const char *version)
{
    char tag[200],mark[LI_CAP];
    int n=snprintf(tag,sizeof tag,"%s@%s",name,version);
    if (n<0 || (size_t)n>=sizeof tag) return 0;
    return li_dos_short_tag(tag) ||
           (li_join(mark,dir,"LMXTAG.DAT") && li_save(mark,tag));
}

/* A separate namespace prevents collision with any valid module name.
   Like ordinary module tags, the receipt disambiguates short FAT names. */
static int li_dos_target(char *path,const char *root,const char *platform,int create)
{
    char tag[112];
    int n=snprintf(tag,sizeof tag,"!target@%s",platform);
    if (n<0 || (size_t)n>=sizeof tag || !li_dos_module(path,root,tag)) return 0;
    if (create<0 || li_folder(path)) return 1;
    if (!create || !li_mkdir(path)) return 0;
    if (li_dos_mark(path,"!target",platform)) return 1;
    li_remove(path);
    return 0;
}

static char *li_dos_payload(const char *source)
{
    const char *suffix=strrchr(source,'.');
    if (suffix && !strcasecmp(suffix,".zip")) return "PACK.ZIP";
    if (suffix && !strcasecmp(suffix,".apk")) return "PACK.APK";
    if (suffix && !strcasecmp(suffix,".gz")) return "PACK.TGZ";
    return "PACK.BIN";
}

/* The publisher signs the original path and URLs. Only the offline copy
   under --from has a short alias. Its signed byte count and digest still
   have to match the exact release requested by the user. */
static const char *li_dos_source(const char *folder,const char *name,const char *source)
{
    static const struct {const char *name,*short_path;} aliases[]={
        {"lmx","apps/GUI.ZIP"}, {"lmx-terminal","apps/TERM.ZIP"},
        {"loader","apps/CMPGUI.ZIP"}, {"loader-terminal","apps/CMPTERM.ZIP"},
        {"lmx-compact","apps/CMPGUI.ZIP"}, {"lmx-compact-terminal","apps/CMPTERM.ZIP"}
    };
    const char *alias=NULL;
    int app=!strncmp(source,"apps/",5);
    if (!app && strncmp(source,"tools/",6)) return source;
    const char *leaf=source+(app ? 5 : 6);
    if (strchr(leaf,'/') || li_dos_component(leaf,strlen(leaf))) return source;
    if (app && strstr(source,"-freedos-")) {
        for (size_t i=0;i<sizeof aliases/sizeof aliases[0];++i) {
            if (!strcmp(name,aliases[i].name)) alias=aliases[i].short_path;
        }
    }
    if (!alias) {
        const char *file=li_dos_payload(leaf);
        if (!strcmp(file,"PACK.ZIP")) alias=app ? "apps/PACK.ZIP" : "tools/PACK.ZIP";
        else if (!strcmp(file,"PACK.TGZ")) alias=app ? "apps/PACK.TGZ" : "tools/PACK.TGZ";
        else if (!strcmp(file,"PACK.APK")) alias=app ? "apps/PACK.APK" : "tools/PACK.APK";
        else alias=app ? "apps/PACK.BIN" : "tools/PACK.BIN";
    }
    char path[LI_CAP];
    if (folder && li_join(path,folder,alias) && li_kind(path)==0 &&
        li_join(path,folder,source) && li_regular(path)) return source;
    return alias;
}

#endif
