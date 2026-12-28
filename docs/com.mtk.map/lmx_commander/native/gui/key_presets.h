#ifndef NC_KEY_PRESETS_H
#define NC_KEY_PRESETS_H
/* XKB default layouts in physical US order, grave through slash.
   A space in a row leaves the key unassigned. Dead keys use their
   spacing accent where available. The panel inserts one scalar. */
static int nc_preset(NcKeyMap *m,const char *id) {
    static const struct { const char *id,*row[4]; } layouts[]={
        {"US",{
            "`1234567890-=qwertyuiop[]\\asdfghjkl;'zxcvbnm,./",
            "~!@#$%^&*()_+QWERTYUIOP{}|ASDFGHJKL:\"ZXCVBNM<>?",
            NULL,NULL
        }},
        {"EL",{
            "`1234567890-=;ςερτυθιοπ[]\\ασδφγηξκλ΄'ζχψωβνμ,./",
            "~!@#$%^&*()_+:ΣΕΡΤΥΘΙΟΠ{}|ΑΣΔΦΓΗΞΚΛ¨\"ΖΧΨΩΒΝΜ<>?",
            "―•½£¼€ϰϗ₯¦°± ·ϛ€® ϒϑͻϙϡ῀ͺ¬ §↓ϕϝϳͼϟϲ΄`ͽ→©ϖϐʹϻ«»",
            " ¹²³¾‰¶Ϗ¤‘’   Ϛϵϱ ¥ϴϽϘϠ¯˘   ↑ΦϜͿϾϞϹ᾿῾Ͽ←   ͵Ϻ…·"
        }},
        {"RU",{
            "ё1234567890-=йцукенгшщзхъ\\фывапролджэячсмитьбю.",
            "Ё!\"№;%:?*()_+ЙЦУКЕНГШЩЗХЪ/ФЫВАПРОЛДЖЭЯЧСМИТЬБЮ,",
            "        ₽",
            NULL
        }},
        {"PT",{
            "'1234567890-=qwertyuiop´[]asdfghjklç~zxcvbnm,.;",
            "\"!@#$%¨&*()_+QWERTYUIOP`{}ASDFGHJKLÇ^ZXCVBNM<>:",
            "¬¹²³£¢¬{[]}\\§/?°®ŧ←↓→øþ´ªºæßðđŋħ̉ĸł´~«»©„“”µ•·̣",
            "¬¡½¾¼⅜¨⅞™±°¿˛/?°®Ŧ¥↑ıØÞ`¯ºÆẞÐªŊĦ̛&Ł˝^<>©‚‘’µ×÷˙"
        }},
        {"PTP",{
            "\\1234567890'«qwertyuiop+´~asdfghjklçºzxcvbnm,.-",
            "|!\"#$%&/()=?»QWERTYUIOP*`^ASDFGHJKLÇªZXCVBNM;:_",
            "¬¹@£§½¬{[]}\\¸@ſ€¶ŧ←↓→øþ¨~`æßðđŋħ̉ĸł´^«»¢„“”µ•·̣",
            "¬¡⅛£$⅜⅝⅞™±°¿˛Ω§¢®Ŧ¥↑ıØÞ˚¯˘ÆẞÐªŊĦ̛&Ł˝ˇ<>©‚‘’º×÷˙"
        }},
        {"GB",{
            "`1234567890-=qwertyuiop[]#asdfghjkl;'zxcvbnm,./",
            "¬!\"£$%^&*()_+QWERTYUIOP{}~ASDFGHJKL:@ZXCVBNM<>?",
            "|¹²³€½¾{[]}\\¸@ſe¶ŧ←↓→øþ¨~`æßðđŋħ̉ĸł´^«»¢„“”µ•·̣",
            "|¡⅛£¼⅜⅝⅞™±°¿˛Ω§E®Ŧ¥↑ıØÞ˚¯˘ÆẞÐªŊĦ̛&Ł˝ˇ<>©‚‘’º×÷˙"
        }},
        {"FR",{
            "²&é\"'(-è_çà)=azertyuiop^$*qsdfghjklmùwxcvbn,;:!",
            "~1234567890°+AZERTYUIOP¨£µQSDFGHJKLM%WXCVBN?./§",
            "¬¹~#{[|`\\^@]}æ«€¶ŧ←↓→øþ¨¤`@ßðđŋħ̉ĸłµ^ł»¢„“”´•·̣",
            "¬¡⅛£$⅜⅝⅞™±°¿˛Æ<¢®Ŧ¥↑ıØÞ˚¯˘ΩẞÐªŊĦ̛&ŁºˇŁ>©‚‘’˝×÷˙"
        }},
        {"DE",{
            "^1234567890ß´qwertzuiopü+#asdfghjklöäyxcvbnm,.-",
            "°!\"§$%&/()=?`QWERTZUIOPÜ*'ASDFGHJKLÖÄYXCVBNM;:_",
            "′¹²³¼½¬{[]}\\¸@ſ€¶ŧ←↓→øþ¨~’æſðđŋħ̣ĸł˝^»«¢„“”µ·…–",
            "″¡⅛£¤⅜⅝⅞™±°¿˛Ω§€®Ŧ¥↑ıØÞ˚¯˘ÆẞÐªŊĦ˙&Ł̣ˇ›‹©‚‘’º×÷—"
        }},
        {"UA",{
            "'1234567890-=йцукенгшщзхїґфівапролджєячсмитьбю.",
            "ʼ!\"№;%:?*()_+ЙЦУКЕНГШЩЗХЇҐФІВАПРОЛДЖЄЯЧСМИТЬБЮ,",
            "́¹²§$°<>•[]—≠јџў®ёњґ    ъ\\ ы     љђ э ћ©  ™ «»/",
            "~ ’₴€    {}–±ЈЏЎ ЁЊҐ    Ъ| Ы     ЉЂ Э Ћ     „“…"
        }},
        {"ES",{
            "º1234567890'¡qwertyuiop`+çasdfghjklñ´zxcvbnm,.-",
            "ª!\"·$%&/()=?¿QWERTYUIOP^*ÇASDFGHJKLÑ¨ZXCVBNM;:_",
            "\\|@#~½¬{[]}\\¸@ſ€¶ŧ←↓→øþ[]}æßðđŋħ̉ĸł~{«»¢„“”µ•·̣",
            "\\¡⅛£$⅜⅝⅞™±°¿˛Ω§¢®Ŧ¥↑ıØÞ˚¯˘ÆẞÐªŊĦ̛&Ł˝ˇ<>©‚‘’º×÷˙"
        }},
        {"IT",{
            "\\1234567890'ìqwertyuiopè+ùasdfghjklòàzxcvbnm,.-",
            "|!\"£$%&/()=?^QWERTYUIOPé*§ASDFGHJKLç°ZXCVBNM;:_",
            "¬¹²³¼½¬{[]}`~@ſ€¶ŧ←↓→øþ[]`æßðđŋħ̉ĸł@#«»¢“”ñµ´·¯",
            "¦¡˝~⅛⅜⅝⅞™±˛¿^Ω§¢®Ŧ¥↑ıØÞ{}˘ÆẞÐªŊĦ̛&Ł¸˚<>©‘’Ñº×¨÷"
        }},
        {"PL",{
            "`1234567890-=qwertyuiop[]\\asdfghjkl;'zxcvbnm,./",
            "~!@#$%^&*()_+QWERTYUIOP{}|ASDFGHJKL:\"ZXCVBNM<>?",
            "¬≠²³¢€½§·«»–¸πœę©ß←↓→óþ¨~`ąśðæŋ’ə…ł´^żźć„”ńµ≤≥̣",
            "∨¡¿£¼‰∧≈¾±°—˛ΩŒĘ®™¥↑↔ÓÞ˚¯˘ĄŚÐÆŊ•Ə̵Ł˝ˇŻŹĆ‘“Ń∞×÷˙"
        }},
        {"TR",{
            "\"1234567890*-qwertyuıopğü,asdfghjklşizxcvbnmöç.",
            "é!'^+%&/()=?_QWERTYUIOPĞÜ;ASDFGHJKLŞİZXCVBNMÖÇ:",
            "<>£#$½¾{[]}\\|@ €¶₺←ûîô ¨~`âß ª  ̉  ´'«»¢„“”µ×·˙",
            "°¡²³¼⅜   ±°¿ Ω  ® ¥ÛÎÔ ˚¯`Â     ̛  ´ˇ<>©‚‘’º ÷˙"
        }},
    };
    static const struct { const char *alias,*name; } aliases[]={
        {"EN","US"},{"AU","US"},{"CA","US"},{"NZ","US"},{"SG","US"},{"PH","US"},{"ZA","US"},
        {"UK","GB"},{"GR","EL"},{"BR","PT"},{"UKR","UA"}
    };
    if (!id || !m) return 0;
    for (size_t i=0;i<sizeof aliases/sizeof aliases[0];++i)
        if (!strcmp(id,aliases[i].alias)) { id=aliases[i].name; break; }
    for (size_t i=0;i<sizeof layouts/sizeof layouts[0];++i) {
        if (strcmp(id,layouts[i].id)) continue;
        if (!i) {
            memset(m->ch,0,sizeof m->ch);
            m->ch[0][' ']=m->ch[1][' ']=' ';
        }
        for (int level=0;level<4;++level) {
            const char *row=layouts[i].row[level];
            const char *keys=layouts[0].row[0];
            while (row && *row && *keys) {
                uint32_t cp=SDL_StepUTF8(&row,NULL);
                if (cp!=' ') m->ch[level][(unsigned char)*keys]=cp;
                ++keys;
            }
        }
        return 1;
    }
    return 0;
}
#endif
