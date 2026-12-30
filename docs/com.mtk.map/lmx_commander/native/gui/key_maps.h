#ifndef NC_KEY_MAPS_H
#define NC_KEY_MAPS_H
/* A physical position is identified by its unshifted US key. Levels
   are normal, Shift, AltGr/Option and Shift+AltGr/Option. No OS state
   is changed. A map with only a language tag can use a known preset. */
typedef struct {
    uint32_t ch[4][128];
    int nav[4][5]; /* Left, Right, Up, Down, Backspace by level. Zero = unspecified. */
    uint8_t dead[128]; /* one bit per level, independent of the glyph */
    char name[8];
    int english,known;
} NcKeyMap;
static void nc_key_set(NcKeyMap *m,int level,int key,uint32_t ch,int dead) {
    m->ch[level][key]=ch;
    if (dead) m->dead[key]|=1u<<level;
    else m->dead[key]&=~(1u<<level);
}
static int nc_same_keys(const NcKeyMap *a,const NcKeyMap *b) {
    return !memcmp(a->ch,b->ch,sizeof a->ch) && !memcmp(a->dead,b->dead,sizeof a->dead);
}
enum { NC_SYMBOL_FIXED=10, NC_SYMBOL_PAGE=16 };
static struct {
    NcKeyMap fixed[2],imported[40],*shown[4];
    int count,ready,initial;
    int device[4][5];
    uint32_t symbols[2048]; /* room for every sign accepted by nc_is_sign */
    int length;
} keymaps;
#ifdef NC_SDL_TEST
static char nc_test_layouts[512];
#endif
/* Every layout and composition table is shared by both rendering ports. */
#ifdef NC_TERM_KEYBOARD
#include "../port_keyboard_utf.h"
#else
#define nc_map_step(p) SDL_StepUTF8((p),NULL)
#define nc_map_write(ch,out) SDL_UCS4ToUTF8((ch),(out))
#endif
#include "key_compose.h"
#include "key_presets.h"
static NcKeyMap *nc_add_layout(const char *tag) {
    if (!tag || !*tag || keymaps.count>=40) return NULL;
    char id[12]={0};
    for (int j=0;j<11 && tag[j];j++) {
        char c=tag[j];
        id[j]=c=='_'?'-':(c>='a' && c<='z')?c-'a'+'A':c;
    }
    NcKeyMap *m=&keymaps.imported[keymaps.count++];
    memcpy(m->ch,keymaps.fixed[0].ch,sizeof m->ch);
    if (!strncmp(id,"EN-",3)) {
        m->english=1;
        memmove(id,id+3,strlen(id+3)+1);
    } else if (!strcmp(id,"EN")) strcpy(id,"US");
    int portugal=!strcmp(id,"PT-PT");
    id[strcspn(id,"-")]=0;
    if (!strcmp(id,"GR")) strcpy(id,"EL");
    if (!strcmp(id,"UK") && !m->english) strcpy(id,"UA");
    if (!strcmp(id,"GB") || !strcmp(id,"AU") || !strcmp(id,"NZ") || !strcmp(id,"US"))
        m->english=1;
    if (m->english && !strcmp(id,"UK")) strcpy(id,"GB");
    snprintf(m->name,sizeof m->name,"%.3s",id);
    m->known=nc_preset(m,portugal?"PTP":id);
    if (!m->known && m->english) m->known=nc_preset(m,"GB");
    return m;
}

#if defined(SDL_PLATFORM_ANDROID)
#include "key_android.h"
#elif defined(SDL_PLATFORM_WIN32) || (defined(NC_TERM_KEYBOARD) && defined(_WIN32))
#include "key_win.h"
#elif defined(SDL_PLATFORM_MACOS)
#include "key_mac.h"
#elif defined(SDL_PLATFORM_LINUX) || (defined(NC_TERM_KEYBOARD) && defined(__linux__))
#include "key_linux.h"
#endif

static void nc_key_invalidate(void) { keymaps.ready=0; }
static int nc_printable(uint32_t ch) {
    return ch>=33 && (ch<127 || ch>160) && ch<=0x10ffff && ch!=0xfffd &&
        !(ch>=0xd800 && ch<=0xdfff) && !(ch>=0x2000 && ch<=0x200f) &&
        !(ch>=0x2028 && ch<=0x202f) && !(ch>=0x2060 && ch<=0x206f);
}
static const char nc_positions[]="`1234567890-=qwertyuiop[]\\asdfghjkl;'zxcvbnm,./";
static const int nc_plain_nav[]={1107,1108,1101,1102,8};
#ifdef NC_TERM_KEYBOARD
/* Terminal hosts do not have an SDL display to query. Prefer the native
   list, then the locale of the session (including a remote UTF-8 locale). */
static void nc_key_locales(void) {
    const char *names[]={"LC_ALL","LC_CTYPE","LANG",NULL};
    for (int i=0;names[i];i++) {
        const char *v=getenv(names[i]);
        if (!v || !*v) continue;
        size_t n=strcspn(v,".@");
        if (n>=2 && n<12 && strspn(v,"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz_-")>=n) {
            char tag[12];
            memcpy(tag,v,n);
            tag[n]=0;
            nc_add_layout(tag);
        }
        break;
    }
}
#else
static void nc_key_locales(void) {
    SDL_Locale **locales=SDL_GetPreferredLocales(NULL);
    for (int i=0;locales && locales[i];i++) {
        SDL_Locale *lc=locales[i];
        if (!lc->language) continue;
        char tag[40];
        snprintf(tag,sizeof tag,"%s%s%s",lc->language,lc->country?"-":"",lc->country?lc->country:"");
        nc_add_layout(tag);
    }
    SDL_free(locales);
}
static int nc_motion(SDL_Keycode key) {
    switch (key) {
    case SDLK_UP: return 1101;
    case SDLK_DOWN: return 1102;
    case SDLK_PAGEUP: return 1103;
    case SDLK_PAGEDOWN: return 1104;
    case SDLK_HOME: return 1105;
    case SDLK_END: return 1106;
    case SDLK_LEFT: return 1107;
    case SDLK_RIGHT: return 1108;
    default: return 0;
    }
}
/* SDL may return the plain key for any missing level. Keep only explicit
   changes, so an unmodified arrow cannot mask a native XKB assignment. */
static void nc_device_keys(void) {
    static const SDL_Scancode scan[]={SDL_SCANCODE_LEFT,SDL_SCANCODE_RIGHT,
        SDL_SCANCODE_UP,SDL_SCANCODE_DOWN,SDL_SCANCODE_BACKSPACE};
    for (int i=0;i<5;i++) {
        for (int level=0;level<4;level++) {
            SDL_Keymod mods=(level&1?SDL_KMOD_SHIFT:0)|(level&2?SDL_KMOD_MODE:0);
            SDL_Keycode k=SDL_GetKeyFromScancode(scan[i],mods,false);
            int code=i==4?(k==SDLK_DELETE?1110:k==SDLK_BACKSPACE?8:0):nc_motion(k);
            int base=keymaps.device[0][i]?keymaps.device[0][i]:nc_plain_nav[i];
            if (code && code!=base) keymaps.device[level][i]=code;
        }
    }
}
/* Match the SDL physical map against the imported ones. A guess based on
   the device locale must never change the fixed US or Greek buttons. */
static int nc_key_active(void) {
    if (!SDL_HasKeyboard()) return -1;
    nc_device_keys();
    int best=-1,score=0;
    NcKeyMap actual={0};
    for (const char *s=nc_positions;*s;s++) {
        for (int level=0;level<4;level++) {
            SDL_Keymod mods=(level&1?SDL_KMOD_SHIFT:0)|(level&2?SDL_KMOD_MODE:0);
            uint32_t ch=SDL_GetKeyFromScancode(nc_key_position(*s),mods,false);
            if (nc_printable(ch)) actual.ch[level][(int)*s]=ch;
        }
    }
    for (int i=0;i<keymaps.count;i++) {
        int points=0;
        for (const char *s=nc_positions;*s;s++)
            if (actual.ch[0][(int)*s] && actual.ch[0][(int)*s]==keymaps.imported[i].ch[0][(int)*s]) points++;
        if (points>score) { best=i;score=points; }
    }
    if (score<32) {
        if (!actual.ch[0]['a'] || !actual.ch[0]['q']) return -1;
        if (actual.ch[0]['a']=='a' && actual.ch[0]['q']=='q' && actual.ch[0]['z']=='z' &&
            actual.ch[0][';']==';' && actual.ch[1]['2']=='@') return -2;
        NcKeyMap *m=nc_add_layout("SYS");
        if (!m) return -1;
        best=keymaps.count-1;
        m->known=1;
    }
    if (best<0) return -1;
    NcKeyMap *m=&keymaps.imported[best];
    for (int level=0;level<4;level++) for (int k=0;k<128;k++) {
        uint32_t ch=actual.ch[level][k];
        /* SDL may expose only a fallback glyph for a native dead key. */
        if (ch && !(m->dead[k]&(1u<<level)) && (level<2 || (!m->ch[level][k] && ch!=actual.ch[level-2][k])))
            m->ch[level][k]=ch;
    }
    return best;
}
#endif
/* Punctuation, currency, arrows and mathematical signs only. In particular
   never use a non-ASCII letter, a combining mark or an invisible character
   as a spare symbol just because it is outside the current alphabet. */
static int nc_is_sign(uint32_t c) {
    return (c>=33 && c<=47) || (c>=58 && c<=64) || (c>=91 && c<=96) || (c>=123 && c<=126) ||
        (c>=161 && c<=191 && c!=170 && c!=173 && c!=181 && c!=186) || c==215 || c==247 ||
        c==0x37e || c==0x387 || c==0x55e || c==0x589 || c==0x60c || c==0x61b || c==0x61f ||
        (c>=0x2010 && c<=0x2027) || (c>=0x2030 && c<=0x205e) ||
        (c>=0x20a0 && c<=0x20c0) || c==0x2116 || c==0x2122 ||
        (c>=0x2190 && c<=0x22ff) || (c>=0x2300 && c<=0x23ff) ||
        (c>=0x25a0 && c<=0x27bf) || (c>=0x3001 && c<=0x3003) ||
        (c>=0x3008 && c<=0x3011) || (c>=0xff01 && c<=0xff5e && nc_is_sign(c-0xfee0));
}
static void nc_sign(uint32_t c) {
    if (!nc_is_sign(c) || (size_t)keymaps.length>=sizeof keymaps.symbols/sizeof *keymaps.symbols) return;
    for (int j=0;j<keymaps.length;j++) if (keymaps.symbols[j]==c) return;
    keymaps.symbols[keymaps.length++]=c;
}
static void nc_signs(const char *s) {
    while (*s) nc_sign(nc_map_step(&s));
}
static void nc_key_prepare(void) {
    if (keymaps.ready) return;
    memset(&keymaps,0,sizeof keymaps);
    keymaps.ready=1;
    for (int i=0;i<2;i++) {
        NcKeyMap *m=keymaps.shown[i]=&keymaps.fixed[i];
        strcpy(m->name,i?"EL":"US");
        nc_preset(m,"US");
        if (i) nc_preset(m,"EL");
    }
    int active=-1;
#ifdef NC_SDL_TEST
    if (*nc_test_layouts) {
        char list[sizeof nc_test_layouts];
        strcpy(list,nc_test_layouts);
        for (char *p=list;*p;) {
            p+=strspn(p," ");
            char *end=p+strcspn(p," ");
            if (*end) *end++=0;
            if (*p) nc_add_layout(p);
            p=end;
        }
    } else
#endif
    {
#if defined(SDL_PLATFORM_ANDROID)
        nc_import_android();
#elif defined(SDL_PLATFORM_WIN32) || (defined(NC_TERM_KEYBOARD) && defined(_WIN32))
        nc_import_win();
#elif defined(SDL_PLATFORM_MACOS)
        nc_import_mac();
#elif defined(SDL_PLATFORM_LINUX) || (defined(NC_TERM_KEYBOARD) && defined(__linux__))
        nc_import_linux();
#endif
#ifdef NC_TERM_KEYBOARD
        nc_key_locales();
#else
        if (!keymaps.count) nc_key_locales();
        active=nc_key_active();
#endif
    }
    int slots=2;
    for (int english=0;english<=1 && slots<4;english++) {
        for (int i=0;i<keymaps.count && slots<4;i++) {
            NcKeyMap *m=&keymaps.imported[i];
            if (m->english!=english || !strcmp(m->name,"US") || !strcmp(m->name,"EL")) continue;
            if (!m->known && nc_same_keys(m,&keymaps.fixed[0])) continue;
            if (slots==3 && !strcmp(keymaps.shown[2]->name,m->name)) {
                if (nc_same_keys(keymaps.shown[2],m)) continue;
                strcat(m->name,"2");
            }
            keymaps.shown[slots++]=m;
        }
    }
    if (active==-1 && keymaps.count) active=0;
    if (active>=0) {
        NcKeyMap *a=&keymaps.imported[active];
        for (int i=0;i<slots;i++) if (!strcmp(a->name,keymaps.shown[i]->name)) keymaps.initial=i;
    }
    /* The fixed language buttons keep their alphabets. Laptop navigation
       belongs to the device even if its active language has no button. */
    if (keymaps.count) {
        NcKeyMap *current=&keymaps.imported[active>=0?active:0];
        for (int i=0;i<2;i++)
            memcpy(keymaps.fixed[i].nav,current->nav,sizeof current->nav);
    }
    /* Only the 26 US letter positions change. Keep Shift+1 through
       Shift+0 below the digits and put the other shifted US signs first
       on the two lower rows. Unshifted punctuation has its own keys. */
    nc_signs("!@#$%^&*()");
    nc_signs("_+{}<>:\"?|~");
    /* Include every device layout, even those without a language button. */
    for (int level=0;level<4;level++)
        for (int i=0;i<keymaps.count;i++)
            for (const char *s=nc_positions;*s;s++) {
                uint32_t ch=keymaps.imported[i].ch[level][(int)*s];
                if (ch>127) nc_sign(ch);
            }
    /* Complete only the last page, after all imported signs. */
    const char *p="№€£°±×÷—«»¥©®™§…≠≈≤≥∞√∑∏∫∆∇∂∈∉∅∩∪⊂⊃⊆⊇";
    while ((keymaps.length-NC_SYMBOL_FIXED)%NC_SYMBOL_PAGE && *p)
        nc_sign(nc_map_step(&p));
}
int nc_key_default(void) {
    nc_key_prepare();
    return keymaps.initial;
}
char *nc_key_title(int layout) {
    nc_key_prepare();
    return layout>=0 && layout<4 && keymaps.shown[layout]?keymaps.shown[layout]->name:"";
}
static int nc_key_utf(uint32_t ch,char *out) {
    if (!nc_printable(ch)) { *out=0; return 0; }
    *nc_map_write(ch,out)=0;
    return 1;
}
static int nc_key_level(const NcKeyMap *m,int ascii,int shift,int altgr) {
    int base=altgr && m->ch[2][ascii]?2:0;
    uint32_t lo=m->ch[base][ascii],hi=m->ch[base+1][ascii];
    if (altgr && shift==1 && m->ch[3][ascii]) return 3;
    int upper=shift==1 || (shift==2 && !(m->dead[ascii]&(3u<<base)) &&
              !nc_is_sign(lo) && !nc_is_sign(hi) && (lo<'0' || lo>'9'));
    return upper && hi?base+1:base;
}
int nc_key_letter(int layout,int ascii,int shift,int altgr,char *out) {
    if (!*nc_key_title(layout) || ascii<0 || ascii>=128) return 0;
    const NcKeyMap *m=keymaps.shown[layout];
    return nc_key_utf(m->ch[nc_key_level(m,ascii,shift,altgr)][ascii],out);
}
int nc_key_dead(int layout,int ascii,int shift,int altgr) {
    if (!*nc_key_title(layout) || ascii<0 || ascii>=128) return 0;
    const NcKeyMap *m=keymaps.shown[layout];
    int level=nc_key_level(m,ascii,shift,altgr);
    return (m->dead[ascii]&(1u<<level))?(int)m->ch[level][ascii]:0;
}
int nc_key_nav(int layout,int index,int shift,int altgr,char *label) {
    static const int laptop[]={1105,1106,1103,1104};
    static const char *const names[]={"↑","↓","PgU","PgD","Hom","End","←","→"};
    nc_key_prepare();
    if (index<0 || index>=5) return 0;
    const NcKeyMap *m=layout>=0 && layout<4 && keymaps.shown[layout]?
                      keymaps.shown[layout]:keymaps.shown[0];
    int level=(shift==1)+2*!!altgr;
    int code=keymaps.device[level][index];
    if (!code) code=m->nav[level][index];
    if (!code && level==3) {
        code=keymaps.device[2][index];
        if (!code) code=m->nav[2][index];
    }
    if (!code && altgr && index<4) code=laptop[index];
    if (!code) code=keymaps.device[0][index];
    if (!code) code=m->nav[0][index];
    if (!code) code=nc_plain_nav[index];
    strcpy(label,index==4?(code==1110?"Del":"⌫"):names[code-1101]);
    return code;
}
int nc_key_pages(void) {
    nc_key_prepare();
    return (keymaps.length-NC_SYMBOL_FIXED+NC_SYMBOL_PAGE-1)/NC_SYMBOL_PAGE;
}
int nc_key_symbol(int position,int page,char *out) {
    /* Index into qwertyuiop[]asdfghjkl;'zxcvbnm,./. Leave punctuation
       to the ordinary US map, including its Shift level. */
    static const signed char slots[]={
         0, 1, 2, 3, 4, 5, 6, 7, 8, 9,-1,-1,
        10,11,12,13,14,15,16,17,18,-1,-1,
        19,20,21,22,23,24,25,-1,-1,-1
    };
    if ((unsigned)position>=sizeof slots/sizeof *slots || slots[position]<0 ||
        page<0 || page>=nc_key_pages()) return 0;
    int i=slots[position];
    if (i>=NC_SYMBOL_FIXED) i+=page*NC_SYMBOL_PAGE;
    return i<keymaps.length && nc_key_utf(keymaps.symbols[i],out);
}
#endif
