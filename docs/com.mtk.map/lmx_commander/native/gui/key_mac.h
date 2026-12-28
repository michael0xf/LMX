#ifndef NC_KEY_MAC_H
#define NC_KEY_MAC_H
#ifdef __clang__
#include <Carbon/Carbon.h>

/* Positions indexed by the Mac virtual key code. ISO swaps the grave
   and extra section key. Option occupies the two AltGr levels. */
static void nc_mac_fill(NcKeyMap *map,const UCKeyboardLayout *layout) {
    static const char keys[]="asdfhgzxcv\0bqweryt123465=97-80]ou[ip\0lj'k;\\,/nm.\0 `";
    UInt32 type=LMGetKbdType();
    int iso=KBGetLayoutType(type)==kKeyboardISO;
    for (int level=0;level<4;++level) {
        UInt32 mods=((level&1)?shiftKey:0)|((level&2)?optionKey:0);
        for (UInt16 pos=0;pos<sizeof keys-1;++pos) {
            unsigned char ascii=(unsigned char)keys[pos];
            if (!ascii) continue;
            UInt16 code=(iso && ascii=='`')?10:pos;
            UniChar text[8];
            UniCharCount n=0;
            UInt32 dead=0;
            if (UCKeyTranslate(layout,code,kUCKeyActionDown,mods>>8,type,
                               0,&dead,8,&n,text)!=noErr) continue;
            if (dead) {
                /* Read the spacing glyph with a fresh local state. */
                UInt32 initial=0;
                if (UCKeyTranslate(layout,code,kUCKeyActionDown,mods>>8,type,
                                   kUCKeyTranslateNoDeadKeysMask,&initial,8,&n,text)!=noErr) continue;
            }
            if (!n) continue;
            uint32_t c=text[0];
            if (n==2 && c>=0xd800 && c<=0xdbff && text[1]>=0xdc00 && text[1]<=0xdfff)
                c=0x10000+((c-0xd800)<<10)+(text[1]-0xdc00);
            else if (n!=1) continue;
            if (c<32 || (c>=127 && c<160) || (c>=0xd800 && c<=0xdfff) || c==0xfffd) continue;
            nc_key_set(map,level,ascii,c,dead!=0);
        }
    }
}
static void nc_import_mac(void) {
    /* false restricts the list to enabled sources. Input methods may
       report a language without a Unicode keyboard layout. */
    CFArrayRef sources=TISCreateInputSourceList(NULL,false);
    if (!sources) return;
    for (CFIndex i=0;i<CFArrayGetCount(sources);++i) {
        TISInputSourceRef src=(TISInputSourceRef)CFArrayGetValueAtIndex(sources,i);
        CFStringRef kind=TISGetInputSourceProperty(src,kTISPropertyInputSourceCategory);
        if (!kind || !CFEqual(kind,kTISCategoryKeyboardInputSource)) continue;
        CFBooleanRef selectable=TISGetInputSourceProperty(src,kTISPropertyInputSourceIsSelectCapable);
        if (!selectable || !CFBooleanGetValue(selectable)) continue;
        CFArrayRef langs=TISGetInputSourceProperty(src,kTISPropertyInputSourceLanguages);
        if (!langs || !CFArrayGetCount(langs)) continue;
        char tag[96];
        if (!CFStringGetCString(CFArrayGetValueAtIndex(langs,0),tag,sizeof tag,kCFStringEncodingUTF8)) continue;
        NcKeyMap *map=nc_add_layout(tag);
        if (!map) continue;
        CFDataRef data=TISGetInputSourceProperty(src,kTISPropertyUnicodeKeyLayoutData);
        if (data && CFDataGetLength(data)>0) {
            const UCKeyboardLayout *layout=(const UCKeyboardLayout *)CFDataGetBytePtr(data);
            if (layout) nc_mac_fill(map,layout);
        }
    }
    CFRelease(sources);
}
#else
/* The compiler cannot consume Apple's frameworks. Use the SDL locale path. */
static void nc_import_mac(void) {}
#endif
#endif
