#ifndef NC_PORT_KEYBOARD_TERMINAL_H
#define NC_PORT_KEYBOARD_TERMINAL_H
#include "port_frame.h"
#include <wchar.h>
#ifdef _WIN32
#include <port_console.h>
#else
extern int wcwidth(wchar_t);
#endif
#include "gui/key_maps.h"

/* keyboard.lm2 owns every command, caption and logical position. The terminal
   measures one row at a time and retains the exact cells used for each key. */
typedef struct {
    int x,y,w,role;
    char label[20];
} NcTermKey;
static struct {
    NcTermKey keys[7][13];
    int x,y,w,h,flipped,visible,table,editor;
    char queue[64];
    unsigned offset;
} nc_pad;

static inline int nc_key_available(void) { return !nc_plain; }
void nc_keyboard_active(int on) {
    memset(&nc_pad,0,sizeof nc_pad);
    if (on) nc_key_invalidate();
}
void nc_keyboard_whole(int on) { (void)on; }
int nc_key_touch(void) { return 0; }
static inline void nc_key_frame(void) {}
void nc_key_grid(int engineering) { (void)engineering; }

int nc_keyboard_begin(int page,int *x,int *y,int *w,int *h,int flipped,int slot_y) {
    (void)page;
    nc_pad.visible=0;
    if (nc_frame.failed || *w<13 || *h<9 || (*h==9 && *w<32) || *x<0 || *y<0 ||
        *x+*w>nc_frame.cols || *y+*h>nc_frame.rows) return 0;
    int top,rows;
    if (slot_y>*y && slot_y<*y+*h) {
        /* The calculator reserves its own shared keyboard slot. */
        top=slot_y;
        rows=*y+*h-top;
        if (rows<6 || (rows==6 && *w<32)) return 0;
        flipped=0;
    } else {
        rows=*h/2;
        if (rows<7) rows=*h==9?6:7;
        *h-=rows+1;
        top=flipped?*y:*y+*h+1;
        if (flipped) *y+=rows+1;
    }
    nc_pad.x=*x; nc_pad.y=top; nc_pad.w=*w; nc_pad.h=rows;
    nc_pad.flipped=flipped;
    memset(nc_pad.keys,0,sizeof nc_pad.keys);
    if (nc_frame_line(flipped?top+rows:top-1,*x,*w,0))
        for (int j=0;j<*w;j++) nc_frame_glyph("─",3,1);
    return 1;
}
void nc_keycap(int row,int col,int role,const char *label) {
    if (row<0 || row>=7 || col<0 || col>=13 || !label || !*label) return;
    NcTermKey *k=&nc_pad.keys[row][col];
    if (strlen(label)>=sizeof k->label) return;
    strcpy(k->label,label);
    k->role=role==4?4:role==48?32:30;
}
static int nc_term_key_width(uint32_t ch) {
#ifdef _WIN32
    int width=nc_width(ch);
#else
    int width=wcwidth((wchar_t)ch);
#endif
    return width>0 && width<=2?width:1;
}
static int nc_term_measure(const char *p) {
    int n=0;
    while (*p) n+=nc_term_key_width(nc_map_step(&p));
    return n;
}
static void nc_term_key_draw(NcTermKey *key,const char *label,int width) {
    int n=nc_term_measure(label);
    int left=width>n?(width-n)/2:0;
    if (!nc_frame_line(key->y,key->x,width,key->role)) return;
    for (int j=0;j<left;j++) nc_frame_glyph(" ",1,1);
    int room=width-left;
    while (*label && room>0) {
        const char *first=label;
        int w=nc_term_key_width(nc_map_step(&label));
        if (w>room) break;
        nc_frame_glyph(first,(size_t)(label-first),w);
        room-=w;
    }
}
static const char *nc_term_compact(const char *label) {
    static const char *const short_names[][2]={
        {"Esc","⎋"},{"Del","⌦"},{"Скр","↓"},{"Tab","↹"},{"Ins","I"},
        {"Ctrl","^"},{"Alt","A"},{"#+=","#"},{"2nd","2ⁿ"},{"AI+","AI"},
        {"Vars","V"},{"ClrV","V×"},{"Ans","A"},{"Eval","↵"},
        {"asin","as"},{"acos","ac"},{"atan","at"},{"ln1p","l1"},{"eˣ-1","e1"},
        {"sinh","sh"},{"cosh","ch"},{"tanh","th"},{"rad","r"},{"deg","°"},
        {"ceil","⌈⌉"},{"flr","⌊⌋"},{"sgn","±"},{"rint","ri"},{"rnd","rd"},
        {"Hom","⇱"},{"End","⇲"},{"PgU","⇞"},{"PgD","⇟"}
    };
    for (size_t i=0;i<sizeof short_names/sizeof short_names[0];i++)
        if (!strcmp(label,short_names[i][0])) return short_names[i][1];
    return label;
}
static int nc_term_natural(const char *text) {
    return *text?nc_term_measure(text):1;
}
/* Keep complete captions when possible. A wrapped group keeps its logical
   row and column, so its second line still uses the same key dispatch. */
static void nc_term_row(int row,int first,int end,int room,int y) {
    NcTermKey *keys=nc_pad.keys[row];
    const char *labels[13];
    int n=end-first,required=0;
    for (int i=first;i<end;i++) {
        labels[i]=keys[i].label;
        keys[i].w=nc_term_natural(labels[i]);
        required+=keys[i].w;
    }
    if (required>room) for (int i=first;i<end;i++) {
        if (row==1) {
            /* Preserve Fα, Fβ and Fγ before shortening other F captions. */
            if (i<9 || (i<12 && room<16)) ++labels[i];
        } else labels[i]=nc_term_compact(labels[i]);
        required-=keys[i].w;
        keys[i].w=nc_term_natural(labels[i]);
        required+=keys[i].w;
    }
    while (required>room) {
        int widest=first;
        for (int i=first+1;i<end;i++) if (keys[i].w>keys[widest].w) widest=i;
        if (keys[widest].w<=1) break;
        --keys[widest].w;
        --required;
    }
    int gap=room-required>=n-1;
    int spare=room-required-gap*(n-1),x=nc_pad.x;
    for (int i=first;i<end;i++) {
        NcTermKey *key=&keys[i];
        key->x=x; key->y=y;
        key->w+=(i-first+1)*spare/n-(i-first)*spare/n;
        if (key->role) {
            if (!gap && key->role!=4) key->role=(i&1)?32:30;
            nc_term_key_draw(key,labels[i],key->w);
        }
        x+=key->w+gap;
    }
}
static inline void nc_key_commit(int table,int editing) {
    static const int count[]={11,13,12,13,12,13,9};
    static const int priority[]={1,3,4,0,5,2,6};
    nc_pad.table=table;
    nc_pad.editor=editing;
    int side=nc_pad.h==6,rows=7-side,cut[7]={0};
    int width=nc_pad.w-(side?10:0);
    /* In a shallow stacked panel, group F1..Fγ at the right. Caps sits
       between Fβ and Fγ. Leave the top corner for the panel expand button. */
    if (side) for (int i=0;i<13;i++) {
        NcTermKey *key=&nc_pad.keys[1][i];
        key->x=nc_pad.x+nc_pad.w-(i==12?5:8+(i/3)%2-3*(i%3));
        key->y=nc_pad.y+1+i/3;
        key->w=2;
        nc_term_key_draw(key,key->label,2);
    }
    for (int j=0;j<7 && rows<nc_pad.h;j++) {
        int r=priority[j],need=0,n=count[r];
        NcTermKey *keys=nc_pad.keys[r];
        for (int i=0;i<n;i++) need+=nc_term_natural(keys[i].label);
        if (need<=width) continue;
        int left=0;
        while (2*left<need && cut[r]<n-1) left+=nc_term_natural(keys[cut[r]++].label);
        if (r==1) cut[r]=6;
        ++rows;
    }
    int line=0;
    for (int r=0;r<7;r++) {
        if (side && r==1) continue;
        for (int part=0;part<=!!cut[r];part++) {
            int y=nc_pad.y+line+((nc_pad.h-rows)*(line+1))/(rows+1);
            int room=width;
            if (nc_pad.flipped && y==nc_pad.y && room>=count[r]+4) room-=4;
            nc_term_row(r,part?cut[r]:0,!part && cut[r]?cut[r]:count[r],room,y);
            ++line;
        }
    }
    nc_pad.visible=1;
}
/* nc_frame also catches the launcher in a title, navigation or input bar.
   A later overlay may have replaced the original key, so check its role. */
static inline int nc_terminal_key_hit(int x,int y) {
    if (nc_frame.failed || x<0 || y<0 || x>=nc_frame.cols || y>=nc_frame.rows) return 1202;
    int role=nc_frame.cells[y*nc_frame.cols+x].role;
    if (role==NC_KEY_BUTTON) return 1526;
    if (!nc_pad.visible || x<nc_pad.x || y<nc_pad.y ||
        x>=nc_pad.x+nc_pad.w || y>=nc_pad.y+nc_pad.h) return 1202;
    for (int r=0;r<7;r++) for (int c=0;c<13;c++) {
        NcTermKey *key=&nc_pad.keys[r][c];
        if (key->role && role==key->role && y==key->y &&
            x>=key->x && x<key->x+key->w) return 1600+r*16+c;
    }
    return 0;
}

/* Engineering expressions and missed dead-key pairs must reach the same
   editor one Unicode scalar per input event, before reading more devices. */
static inline int nc_key_pending(char *out) {
    const char *p=nc_pad.queue+nc_pad.offset;
    if (!*p) return 0;
    *nc_map_write(nc_map_step(&p),out)=0;
    nc_pad.offset=(unsigned)(p-nc_pad.queue);
    return 2000;
}
int nc_key_text(const char *value,char *out) {
    if (!value || strlen(value)>=sizeof nc_pad.queue) return 0;
    strcpy(nc_pad.queue,value);
    nc_pad.offset=0;
    return nc_key_pending(out);
}
int nc_key_miss(int pending,const char *next,int dead,char *out) {
    char pair[9];
    char *tail=nc_map_write((uint32_t)pending,pair);
    if (dead) *tail=0;
    else strcpy(tail,next);
    return nc_key_text(pair,out);
}
int nc_key_shortcut(int code,int ascii,int shift,int chord,char *out) {
    int ctrl=chord==3002,alt=chord==3003;
    (void)out;
    if (code==9) return ctrl?(shift?1512:1511):(shift?1111:9);
    if (code==13) {
        if (nc_pad.table && (ctrl || shift)) return ctrl?1814:1813;
        if (alt) return 1510;
        return ctrl?(shift?1534:1533):13;
    }
    if (code==1010 && shift) return 1513;
    if (alt && (code==1001 || code==1002)) return code+500;
    if (code>=1101 && code<=1108) {
        if (shift && (nc_pad.table || nc_pad.editor)) return code+700;
        if (!ctrl) return code;
        if (code==1105 || code==1106) return code+7;
        if (code==1103 || code==1104) return code+435;
        if (!nc_pad.table && !nc_pad.editor) return code<1103?code+114:code+110;
    }
    if (code==1109 && ctrl) return shift?1532:1531;
    if (code==1109 && shift) return 22;
    if (code!=2000) return code;
    if (ctrl && shift && ascii=='f') return 1535;
    if (ctrl && ascii=='[') return 1536;
    if (ctrl && ascii==']') return 1537;
    if (ascii>='a' && ascii<='z') return alt?1300+ascii:ascii-'a'+1;
    return 0;
}
#endif
