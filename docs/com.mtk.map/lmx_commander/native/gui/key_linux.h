#ifndef NC_KEY_LINUX_H
#define NC_KEY_LINUX_H

/* Read-only Linux desktop import. All desktop libraries are optional.
   Use the active SDL display, never start a display, session bus or tool. */
#include <fcntl.h>
#include <sys/stat.h>
#include <unistd.h>
#include <stdio.h>

typedef struct {
    char layout[512], variant[512], options[512], model[64];
} NcXkbNames;

static void nc_xkb_copy(char *dst, size_t cap, const char *src) {
    if (src && strlen(src)<cap) memcpy(dst,src,strlen(src)+1);
}

/* Read a bounded regular file, without evaluating shell syntax. */
static void nc_xkb_file(NcXkbNames *names, const char *path, int kde) {
    int flags=O_RDONLY|O_NONBLOCK;
#ifdef O_CLOEXEC
    flags|=O_CLOEXEC;
#endif
    int fd=open(path,flags);
    if (fd<0) return;
    struct stat st;
    char buf[16384];
    ssize_t n=fstat(fd,&st)==0 && S_ISREG(st.st_mode)?read(fd,buf,sizeof buf-1):-1;
    close(fd);
    if (n<=0) return;
    buf[n]=0;
    int active=!kde;
    for (char *line=buf,*next;line;line=next) {
        next=strchr(line,'\n');
        if (next) *next++=0;
        line+=strspn(line," \t");
        if (kde && *line=='[') active=!strncmp(line,"[Layout]",8);
        if (!active) continue;
        char *v=strchr(line,'=');
        if (!v) continue;
        *v++=0;
        v+=strspn(v," \t\"'");
        v[strcspn(v," \t\r\"'#")]=0;
        if (!strcmp(line,kde?"LayoutList":"XKBLAYOUT")) nc_xkb_copy(names->layout,sizeof names->layout,v);
        if (!strcmp(line,kde?"VariantList":"XKBVARIANT")) nc_xkb_copy(names->variant,sizeof names->variant,v);
        if (!strcmp(line,kde?"Options":"XKBOPTIONS")) nc_xkb_copy(names->options,sizeof names->options,v);
        if (!strcmp(line,kde?"Model":"XKBMODEL")) nc_xkb_copy(names->model,sizeof names->model,v);
    }
}

#ifndef NC_TERM_KEYBOARD
#define NC_KSYM(lib,name,ret,args) ret (*name) args=lib?(ret (*) args)SDL_LoadFunction(lib,#name):NULL

/* GNOME stores an ordered array of (type, id) pairs, for example
   [('xkb','us+intl'),('xkb','ru')]. Ignore IME engine identifiers. */
static void nc_xkb_gnome(NcXkbNames *names) {
    static SDL_SharedObject *lib;
    /* Keep the module owning the registered GObject type resident. */
    if (!lib) lib=SDL_LoadObject("libdconf.so.1");
    if (!lib) return;
    NC_KSYM(lib,dconf_client_new,void *,(void));
    NC_KSYM(lib,dconf_client_read,void *,(void *,const char *));
    NC_KSYM(lib,g_object_unref,void,(void *));
    NC_KSYM(lib,g_variant_unref,void,(void *));
    NC_KSYM(lib,g_variant_is_of_type,int,(void *,const char *));
    NC_KSYM(lib,g_variant_n_children,size_t,(void *));
    NC_KSYM(lib,g_variant_get_child,void,(void *,size_t,const char *,...));
    if (!dconf_client_new || !dconf_client_read || !g_object_unref || !g_variant_unref ||
        !g_variant_is_of_type || !g_variant_n_children || !g_variant_get_child) return;
    void *client=dconf_client_new();
    if (!client) return;
    void *sources=dconf_client_read(client,"/org/gnome/desktop/input-sources/sources");
    if (sources && g_variant_is_of_type(sources,"a(ss)")) {
        size_t count=g_variant_n_children(sources);
        for (size_t i=0;i<count && i<64;i++) {
            const char *type=NULL,*id=NULL;
            g_variant_get_child(sources,i,"(&s&s)",&type,&id);
            if (!type || strcmp(type,"xkb") || !id || !*id) continue;
            const char *plus=strchr(id,'+'),*variant=plus?plus+1:"";
            size_t key=plus?(size_t)(plus-id):strlen(id);
            size_t a=strlen(names->layout),b=strlen(names->variant);
            if (!key || a+key+2>sizeof names->layout || b+strlen(variant)+2>sizeof names->variant) break;
            if (a) { names->layout[a++]=','; names->variant[b++]=','; }
            memcpy(names->layout+a,id,key);
            names->layout[a+key]=0;
            strcpy(names->variant+b,variant);
        }
    }
    if (sources) g_variant_unref(sources);
    /* Options apply to the whole list of GNOME input sources. */
    void *options=names->layout[0]?dconf_client_read(client,"/org/gnome/desktop/input-sources/xkb-options"):NULL;
    if (options && g_variant_is_of_type(options,"as")) {
        size_t count=g_variant_n_children(options),used=0;
        for (size_t i=0;i<count && i<64;i++) {
            const char *option=NULL;
            g_variant_get_child(options,i,"&s",&option);
            if (!option || !*option) continue;
            size_t len=strlen(option);
            if (used+(used!=0)+len>=sizeof names->options) break;
            if (used) names->options[used++]=',';
            memcpy(names->options+used,option,len+1);
            used+=len;
        }
    }
    if (options) g_variant_unref(options);
    g_object_unref(client);
}

/* XCB cookies and the two fixed-size reply prefixes from the X11 protocol.
   Ask on SDL's existing connection. Do not consume events or wait for a
   stalled X server. Both replies share one short deadline. */
typedef struct { unsigned sequence; } NcXkbCookie;
typedef struct {
    uint8_t response,format;
    uint16_t sequence;
    uint32_t length,atom,after,size,pad[3];
} NcXkbReply;

static void nc_xkb_x11(NcXkbNames *names) {
    const char *driver=SDL_GetCurrentVideoDriver();
    if (!driver || strcmp(driver,"x11")) return;
    int count=0;
    SDL_Window **windows=SDL_GetWindows(&count);
    if (!windows) return;
    void *display=count>0?SDL_GetPointerProperty(SDL_GetWindowProperties(windows[0]),
                                               SDL_PROP_WINDOW_X11_DISPLAY_POINTER,NULL):NULL;
    SDL_free(windows);
    if (!display) return;
    SDL_SharedObject *x=SDL_LoadObject("libX11.so.6");
    SDL_SharedObject *bridge=SDL_LoadObject("libX11-xcb.so.1");
    SDL_SharedObject *lib=SDL_LoadObject("libxcb.so.1");
    if (x && bridge && lib) {
        NC_KSYM(x,XDefaultRootWindow,unsigned long,(void *));
        NC_KSYM(bridge,XGetXCBConnection,void *,(void *));
        NC_KSYM(lib,xcb_intern_atom,NcXkbCookie,(void *,uint8_t,uint16_t,const char *));
        NC_KSYM(lib,xcb_get_property,NcXkbCookie,(void *,uint8_t,uint32_t,uint32_t,uint32_t,uint32_t,uint32_t));
        NC_KSYM(lib,xcb_poll_for_reply,int,(void *,unsigned,void **,void **));
        NC_KSYM(lib,xcb_discard_reply,void,(void *,unsigned));
        NC_KSYM(lib,xcb_flush,int,(void *));
        void *conn=XGetXCBConnection?XGetXCBConnection(display):NULL;
        if (conn && XDefaultRootWindow && xcb_intern_atom && xcb_get_property &&
            xcb_poll_for_reply && xcb_discard_reply && xcb_flush) {
            uint32_t root=(uint32_t)XDefaultRootWindow(display),atom=0;
            Uint64 deadline=SDL_GetTicks()+18;
            for (int phase=0;phase<2;++phase) {
                NcXkbCookie cookie=phase?xcb_get_property(conn,0,root,atom,0,0,1024)
                    :xcb_intern_atom(conn,1,sizeof "_XKB_RULES_NAMES"-1,"_XKB_RULES_NAMES");
                void *raw=NULL,*error=NULL;
                if (xcb_flush(conn)>0)
                    while (!xcb_poll_for_reply(conn,cookie.sequence,&raw,&error) && SDL_GetTicks()<deadline)
                        SDL_Delay(1);
                if (!raw) {
                    if (!error) xcb_discard_reply(conn,cookie.sequence);
                    free(error);
                    break;
                }
                NcXkbReply *reply=(NcXkbReply *)raw;
                if (!phase) atom=reply->atom;
                else if (reply->format==8 && !reply->after && reply->size<=4096 && reply->size<=reply->length*4) {
                    /* rules, model, layout, variant, options (NUL-separated) */
                    char data[4097];
                    memcpy(data,reply+1,reply->size);
                    data[reply->size]=0;
                    char *v=data;
                    for (int i=0;i<5 && v<data+reply->size;i++,v+=strlen(v)+1) {
                        if (i==1) nc_xkb_copy(names->model,sizeof names->model,v);
                        if (i==2) nc_xkb_copy(names->layout,sizeof names->layout,v);
                        if (i==3) nc_xkb_copy(names->variant,sizeof names->variant,v);
                        if (i==4) nc_xkb_copy(names->options,sizeof names->options,v);
                    }
                }
                free(raw);
                if (!atom) break;
            }
        }
    }
    if (lib) SDL_UnloadObject(lib);
    if (bridge) SDL_UnloadObject(bridge);
    if (x) SDL_UnloadObject(x);
}

#endif
static void nc_xkb_names(NcXkbNames *names) {
    nc_xkb_copy(names->layout,sizeof names->layout,getenv("XKB_DEFAULT_LAYOUT"));
    if (names->layout[0]) {
        nc_xkb_copy(names->variant,sizeof names->variant,getenv("XKB_DEFAULT_VARIANT"));
        nc_xkb_copy(names->options,sizeof names->options,getenv("XKB_DEFAULT_OPTIONS"));
        nc_xkb_copy(names->model,sizeof names->model,getenv("XKB_DEFAULT_MODEL"));
        return;
    }
#ifndef NC_TERM_KEYBOARD
    nc_xkb_x11(names);
    if (names->layout[0]) return;
    const char *desktop=getenv("XDG_CURRENT_DESKTOP");
    int kde=desktop && strstr(desktop,"KDE");
    if (!kde) nc_xkb_gnome(names);
    if (names->layout[0]) return;
#endif
    const char *home=getenv("XDG_CONFIG_HOME"),*suffix="/kxkbrc";
    if (!home || !*home) { home=getenv("HOME"); suffix="/.config/kxkbrc"; }
    char path[4096];
    if (home && snprintf(path,sizeof path,"%s%s",home,suffix)<(int)sizeof path)
        nc_xkb_file(names,path,1);
    if (!names->layout[0]) {
        memset(names,0,sizeof *names);
        nc_xkb_file(names,"/etc/default/keyboard",0);
    }
}

/* Unlike strtok, retain the empty variants in e.g. us,ru,de / ,phonetic,. */
static char *nc_xkb_next(char **list) {
    char *item=*list;
    if (!item) return NULL;
    *list=strchr(item,',');
    if (*list) *(*list)++=0;
    return item;
}

typedef struct { const char *rules,*model,*layout,*variant,*options; } NcXkbRuleNames;
static void nc_import_linux(void) {
    NcXkbNames names={0};
    nc_xkb_names(&names);
    if (!*names.layout) return;
#ifndef NC_TERM_KEYBOARD
    SDL_SharedObject *lib=SDL_LoadObject("libxkbcommon.so.0");
    NC_KSYM(lib,xkb_context_new,void *,(int));
    NC_KSYM(lib,xkb_context_unref,void,(void *));
    NC_KSYM(lib,xkb_keymap_new_from_names,void *,(void *,const NcXkbRuleNames *,int));
    NC_KSYM(lib,xkb_keymap_unref,void,(void *));
    NC_KSYM(lib,xkb_keymap_key_by_name,uint32_t,(void *,const char *));
    NC_KSYM(lib,xkb_keymap_key_get_syms_by_level,int,(void *,uint32_t,uint32_t,uint32_t,const uint32_t **));
    NC_KSYM(lib,xkb_keysym_to_utf32,uint32_t,(uint32_t));
    void *ctx=NULL;
    if (xkb_context_new && xkb_context_unref && xkb_keymap_new_from_names && xkb_keymap_unref &&
        xkb_keymap_key_by_name && xkb_keymap_key_get_syms_by_level && xkb_keysym_to_utf32)
        ctx=xkb_context_new(0);
#endif
    char *layouts=names.layout,*variants=names.variant;
    for (int i=0;layouts && i<32;i++) {
        char *id=nc_xkb_next(&layouts),*variant=nc_xkb_next(&variants);
        const char *token="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-";
        if (!*id || strspn(id,token)!=strlen(id) || (variant && strspn(variant,token)!=strlen(variant))) continue;
        /* XKB uses country codes for pt and br. */
        const char *tag=!strcmp(id,"pt")?"pt-PT":!strcmp(id,"br")?"pt-BR":id;
#ifdef NC_TERM_KEYBOARD
        /* Static musl kits use the same presets without loading desktop DSOs. */
        nc_add_layout(tag);
#else
        if (!ctx) { nc_add_layout(tag); continue; }
        NcXkbRuleNames rules={NULL,names.model,id,variant?variant:"",names.options};
        void *keymap=xkb_keymap_new_from_names(ctx,&rules,0);
        if (!keymap) continue;
        NcKeyMap *map=nc_add_layout(tag);
        /* Key names are physical positions, independent of the locale. */
        static const char *rows[]={"1234567890-=","qwertyuiop[]","asdfghjkl;'","zxcvbnm,./"};
        if (map) for (int row=0;row<7;row++) {
            const char *keys=row<4?rows[row]:row==4?"`":row==5?"\\":" ";
            for (int j=0;keys[j];j++) {
                char key[16];
                if (row<4) snprintf(key,sizeof key,"A%c%02d","EDCB"[row],j+1);
                else strcpy(key,row==4?"TLDE":row==5?"BKSL":"SPCE");
                uint32_t code=xkb_keymap_key_by_name(keymap,key);
                if (code==UINT32_MAX) continue;
                for (int level=0;level<4;level++) {
                    const uint32_t *syms=NULL;
                    if (xkb_keymap_key_get_syms_by_level(keymap,code,0,level,&syms)!=1) continue;
                    /* Dead keysyms have no direct UTF-32 mapping. A
                       nodeadkeys variant can give the same glyph as a
                       literal, so import both the glyph and its role. */
                    uint32_t sym=syms[0];
                    int dead=sym>=0xfe50 && sym<=0xfe6e;
                    uint32_t ch=dead?nc_accents[sym-0xfe50].spacing:xkb_keysym_to_utf32(sym);
                    if (ch>=32 && (ch<127 || ch>=160) && ch!=0xfffd && ch<=0x10ffff && !(ch>=0xd800 && ch<=0xdfff))
                        nc_key_set(map,level,(unsigned char)keys[j],ch,dead);
                }
            }
        }
        /* Some laptop maps put Home/End and Prior/Next on level 3.
           A navigation position must never become a deletion key. */
        static const char *const nav[]={"LEFT","RGHT","UP","DOWN","BKSP"};
        /* XKB Home, Left, Up, Right, Down, Prior, Next, End. */
        static const int motion[]={1105,1107,1101,1108,1102,1103,1104,1106};
        if (map) for (int j=0;j<5;j++) {
            uint32_t code=xkb_keymap_key_by_name(keymap,nav[j]);
            if (code==UINT32_MAX) continue;
            for (int level=0;level<4;level++) {
                const uint32_t *syms=NULL;
                if (xkb_keymap_key_get_syms_by_level(keymap,code,0,level,&syms)!=1) continue;
                uint32_t sym=syms[0];
                if (j==4) {
                    if (sym==0xff08) map->nav[level][j]=8;
                    if (sym==0xffff || sym==0xff9f) map->nav[level][j]=1110;
                } else if (sym>=0xff50 && sym<=0xff57)
                    map->nav[level][j]=motion[sym-0xff50];
                else if (sym>=0xff95 && sym<=0xff9c)
                    map->nav[level][j]=motion[sym-0xff95];
            }
        }
        xkb_keymap_unref(keymap);
#endif
    }
#ifndef NC_TERM_KEYBOARD
    if (ctx) xkb_context_unref(ctx);
    if (lib) SDL_UnloadObject(lib);
#endif
}
#undef NC_KSYM
#endif
