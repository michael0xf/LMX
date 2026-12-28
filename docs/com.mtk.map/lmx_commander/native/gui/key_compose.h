#ifndef NC_KEY_COMPOSE_H
#define NC_KEY_COMPOSE_H
/* One UTF-8 pair per base and composed character. These are the two-part
   canonical decompositions with NFC round trips, plus common stroked
   letters. No OS input context or normalization library is needed.
   Rows through U+0326 follow XKB dead_grave .. dead_belowcomma. */
static const struct {
    uint32_t spacing,combining;
    const char *pairs;
} nc_accents[]={
    {0x0060,0x0300,
        "AÀEÈIÌOÒUÙaàeèiìoòuùÜǛüǜNǸnǹЕЀИЍеѐиѝĒḔēḕŌṐōṑWẀwẁÂẦâầĂẰăằÊỀêềÔỒôồƠỜơờƯỪ"
        "ưừYỲyỳἀἂἁἃἈἊἉἋἐἒἑἓἘἚἙἛἠἢἡἣἨἪἩἫἰἲἱἳἸἺἹἻὀὂὁὃὈὊὉὋὐὒὑὓὙὛὠὢὡὣὨὪὩὫαὰεὲηὴιὶοὸ"
        "υὺωὼΑᾺΕῈΗῊ᾿῍ϊῒΙῚ῾῝ϋῢΥῪ¨῭ΟῸΩῺ"},
    {0x00b4,0x0301,
        "AÁEÉIÍOÓUÚYÝaáeéiíoóuúyýCĆcćLĹlĺNŃnńRŔrŕSŚsśZŹzźÜǗüǘGǴgǵÅǺåǻÆǼæǽØǾøǿ¨΅"
        "ΑΆΕΈΗΉΙΊΟΌΥΎΩΏϊΐαάεέηήιίϋΰοόυύωώϒϓГЃКЌгѓкќÇḈçḉĒḖēḗÏḮïḯKḰkḱMḾmḿÕṌõṍŌṒōṓ"
        "PṔpṕŨṸũṹWẂwẃÂẤâấĂẮăắÊẾêếÔỐôốƠỚơớƯỨưứἀἄἁἅἈἌἉἍἐἔἑἕἘἜἙἝἠἤἡἥἨἬἩἭἰἴἱἵἸἼἹἽὀὄ"
        "ὁὅὈὌὉὍὐὔὑὕὙὝὠὤὡὥὨὬὩὭ᾿῎῾῞"},
    {0x005e,0x0302,"AÂEÊIÎOÔUÛaâeêiîoôuûCĈcĉGĜgĝHĤhĥJĴjĵSŜsŝWŴwŵYŶyŷZẐzẑẠẬạậẸỆẹệỌỘọộ"},
    {0x007e,0x0303,"AÃNÑOÕaãnñoõIĨiĩUŨuũVṼvṽÂẪâẫĂẴăẵEẼeẽÊỄêễÔỖôỗƠỠơỡƯỮưữYỸyỹ"},
    {0x00af,0x0304,
        "AĀaāEĒeēIĪiīOŌoōUŪuūÜǕüǖÄǞäǟȦǠȧǡÆǢæǣǪǬǫǭÖȪöȫÕȬõȭȮȰȯȱYȲyȳИӢиӣУӮуӯGḠgḡḶḸ"
        "ḷḹṚṜṛṝαᾱΑᾹιῑΙῙυῡΥῩ"},
    {0x02d8,0x0306,"AĂaăEĔeĕGĞgğIĬiĭOŎoŏUŬuŭУЎИЙийуўЖӁжӂАӐаӑЕӖеӗȨḜȩḝẠẶạặαᾰΑᾸιῐΙῘυῠΥῨ"},
    {0x02d9,0x0307,
        "CĊcċEĖeėGĠgġIİZŻzżAȦaȧOȮoȯBḂbḃDḊdḋFḞfḟHḢhḣMṀmṁNṄnṅPṖpṗRṘrṙSṠsṡŚṤśṥŠṦšṧ"
        "ṢṨṣṩTṪtṫWẆwẇXẊxẋYẎyẏſẛ"},
    {0x00a8,0x0308,
        "AÄEËIÏOÖUÜaäeëiïoöuüyÿYŸΙΪΥΫιϊυϋϒϔЕЁІЇеёіїАӒаӓӘӚәӛЖӜжӝЗӞзӟИӤиӥОӦоӧӨӪөӫ"
        "ЭӬэӭУӰуӱЧӴчӵЫӸыӹHḦhḧÕṎõṏŪṺūṻWẄwẅXẌxẍtẗ"},
    {0x02da,0x030a,"AÅaåUŮuůwẘyẙ"},
    {0x02dd,0x030b,"OŐoőUŰuűУӲуӳ"},
    {0x02c7,0x030c,
        "CČcčDĎdďEĚeěLĽlľNŇnňRŘrřSŠsšTŤtťZŽzžAǍaǎIǏiǐOǑoǒUǓuǔÜǙüǚGǦgǧKǨkǩƷǮʒǯjǰ"
        "HȞhȟ"},
    {0x00b8,0x0327,"CÇcçGĢgģKĶkķLĻlļNŅnņRŖrŗSŞsşTŢtţEȨeȩDḐdḑHḨhḩ"},
    {0x02db,0x0328,"AĄaąEĘeęIĮiįUŲuųOǪoǫ"},
    {0x037a,0x0345,
        "ἀᾀἁᾁἂᾂἃᾃἄᾄἅᾅἆᾆἇᾇἈᾈἉᾉἊᾊἋᾋἌᾌἍᾍἎᾎἏᾏἠᾐἡᾑἢᾒἣᾓἤᾔἥᾕἦᾖἧᾗἨᾘἩᾙἪᾚἫᾛἬᾜἭᾝἮᾞἯᾟὠᾠὡᾡὢᾢ"
        "ὣᾣὤᾤὥᾥὦᾦὧᾧὨᾨὩᾩὪᾪὫᾫὬᾬὭᾭὮᾮὯᾯὰᾲαᾳάᾴᾶᾷΑᾼὴῂηῃήῄῆῇΗῌὼῲωῳώῴῶῷΩῼ"},
    {0x309b,0x3099,
        "かがきぎくぐけげこごさざしじすずせぜそぞただちぢつづてでとどはばひびふぶへべほぼうゔゝゞカガキギクグケゲコゴサザシジスズセゼソゾタダチヂツヅ"
        "テデトドハバヒビフブヘベホボウヴワヷヰヸヱヹヲヺヽヾ"},
    {0x309c,0x309a,"はぱひぴふぷへぺほぽハパヒピフプヘペホポ"},
    {0x0323,0x0323,
        "BḄbḅDḌdḍHḤhḥKḲkḳLḶlḷMṂmṃNṆnṇRṚrṛSṢsṣTṬtṭVṾvṿWẈwẉZẒzẓAẠaạEẸeẹIỊiịOỌoọƠỢ"
        "ơợUỤuụƯỰưựYỴyỵ"},
    {0x0309,0x0309,"AẢaảÂẨâẩĂẲăẳEẺeẻÊỂêểIỈiỉOỎoỏÔỔôổƠỞơởUỦuủƯỬưửYỶyỷ"},
    {0x031b,0x031b,"OƠoơUƯuư"},
    {0x0335,0x0335,"DĐdđHĦhħLŁlłTŦtŧOØoø"},
    {0x1fbf,0x0313,"αἀΑἈεἐΕἘηἠΗἨιἰΙἸοὀΟὈυὐωὠΩὨρῤ"},
    {0x1ffe,0x0314,"αἁΑἉεἑΕἙηἡΗἩιἱΙἹοὁΟὉυὑΥὙωὡΩὩρῥΡῬ"},
    {0x02f5,0x030f,"AȀaȁEȄeȅIȈiȉOȌoȍRȐrȑUȔuȕѴѶѵѷ"},
    {0x0325,0x0325,"AḀaḁ"},
    {0x02cd,0x0331,"BḆbḇDḎdḏKḴkḵLḺlḻNṈnṉRṞrṟTṮtṯZẔzẕhẖ"},
    {0x032d,0x032d,"DḒdḓEḘeḙLḼlḽNṊnṋTṰtṱUṶuṷ"},
    {0x0330,0x0330,"EḚeḛIḬiḭUṴuṵ"},
    {0x032e,0x032e,"HḪhḫ"},
    {0x0324,0x0324,"UṲuṳ"},
    {0x0311,0x0311,"AȂaȃEȆeȇIȊiȋOȎoȏRȒrȓUȖuȗ"},
    {0x0326,0x0326,"SȘsșTȚtț"},
    {0x1fc0,0x0342,"ἀἆἁἇἈἎἉἏἠἦἡἧἨἮἩἯἰἶἱἷἸἾἹἿὐὖὑὗὙὟὠὦὡὧὨὮὩὯαᾶ¨῁ηῆ᾿῏ιῖϊῗ῾῟υῦϋῧωῶ"},
};

int nc_key_compose(int dead,char *text) {
    if (dead<=0 || !text || !*text) return 0;
    const char *p=text;
    uint32_t base=SDL_StepUTF8(&p,NULL),mark=(uint32_t)dead;
    if (*p) return 0;
    if (base==' ' || base==mark) {
        *SDL_UCS4ToUTF8(mark,text)=0;
        return 1;
    }
    /* A spacing glyph is a modifier only on a declared dead key.
       Keep its own glyph for a literal, e.g. Greek tonos on space. */
    switch (mark) {
        case 0x0384: case 0x0027: mark=0x00b4; break;
        case 0x0022: mark=0x00a8; break;
        case 0x02c6: mark='^'; break;
        case 0x02dc: mark='~'; break;
        case 0x00b0: mark=0x02da; break;
    }
    for (size_t i=0;i<sizeof nc_accents/sizeof nc_accents[0];++i) {
        if (mark!=nc_accents[i].spacing && mark!=nc_accents[i].combining) continue;
        p=nc_accents[i].pairs;
        while (*p) {
            uint32_t from=SDL_StepUTF8(&p,NULL);
            uint32_t to=SDL_StepUTF8(&p,NULL);
            if (base==from) {
                *SDL_UCS4ToUTF8(to,text)=0;
                return 1;
            }
        }
        break;
    }
    return 0;
}
#endif
