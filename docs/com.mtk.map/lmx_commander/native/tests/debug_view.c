/* cc -std=c99 -I. tests/debug_view.c -lm -o /tmp/debug_view */
#include "../port_ide_view.h"
#include <assert.h>

static int accept_text(const char *report) {
    char reply[4096] = "reply:\n    status: \"ok\"\n    report: \"";
    char *p = reply+strlen(reply);
    while (*report) {
        char c = *report++;
        if (c=='\n') {
            memcpy(p,"\\012",4);
            p+=4;
        } else {
            if (c=='\\' || c=='"') *p++='\\';
            *p++=c;
        }
    }
    strcpy(p,"\"\n");
    return nc_view_accept(reply);
}
static void type_text(const char *s) {
    for (; *s; ++s) {
        char text[2]={*s,0};
        assert(!nc_view_key(2000,text));
    }
}
#define REPORT(rate,letter) "outcome: standing\nstand: 9\nposition: 4 0\n" \
    "calls: call(number(2), method(Worker\\calc\\main), at(4, 0), places(\n" \
    "    rate :double " rate ",\n    letter :char " letter ",\n" \
    "    n :int 5,\n    unused :int,\n    limit :int 9\n" \
    ")) call(number(1), method(), at(1), places(rate :double 1.0))"
int main(void) {
    setlocale(LC_CTYPE,"");
    nc_view_reset();
    assert(nc_view_count()==0 && !nc_view_editing());
    assert(nc_view_accept("reply:\n    status: \"pending\"\n")==0);
    assert(accept_text(REPORT("0.75","'A'"))==1);
    assert(nc_view_count()==8 && nc_view_selected()==1);
    assert(nc_view_frame()==0 && !strcmp(nc_view_method(0),"Worker\\calc\\main"));
    assert(!strcmp(nc_view_position(0),"4, 0"));
    char statement[]="rate :double 0.75\n";
    assert(nc_view_source("# note\r\n   rate :double 0.75\t\r\n",statement)==1);
    assert(nc_view_source("rate :double 0.75\nrate :double 0.75\n",statement)==-1);
    assert(nc_view_source("rate :double 0.76\n",statement)==-1);
    assert(strstr(nc_view_headline(),"4 0") && strstr(nc_view_line(0),"Worker\\calc\\main"));
    assert(strstr(nc_view_line(6),"R0") && strstr(nc_view_line(4),"no value"));
    /* Two spaces, rate, space colon, double, two spaces, then 0.75. */
    assert(!nc_view_hit(1,15) && nc_view_hit(1,16) && nc_view_hit(1,19));
    assert(!nc_view_hit(1,20) && !nc_view_hit(0,5) && !nc_view_hit(4,15));
    assert(!nc_view_hit(-1,0) && !nc_view_hit(80,0));
    assert(!nc_view_key('I',NULL) && nc_view_editing());
    type_text("0,05");
    assert(strstr(nc_view_note(),"0,05"));
    assert(!nc_view_key(13,NULL) && !nc_view_editing());
    char *req = nc_view_key(1203,NULL);
    assert(req && !strcmp(req,"message:\n    op: \"debug\"\n    action: \"write\"\n"
        "    stand: 9\n    call: 2\n    place: \"rate\"\n    type: \"double\"\n"
        "    seen: \"0.75\"\n    value: \"0.8\"\n\n"));
    assert(!nc_view_key(1203,NULL));
    assert(accept_text("outcome: standing\nstand: 9\nformer: 0.75\nvalue: 0.8")==3);
    assert(accept_text(REPORT("0.8","'A'"))==1);
    assert(strstr(nc_view_note(),"0.75 -> 0.8 -> 0.8") && nc_view_selected()==1);
    nc_view_select(2);
    nc_view_key(13,NULL);
    type_text("3001");
    nc_view_key(8,NULL);
    req=nc_view_key(13,NULL);
    assert(req && strstr(req,"seen: \"65\"") && strstr(req,"value: \"300\""));
    assert(accept_text("outcome: standing\nstand: 9\nformer: 'A'\nvalue: ','")==3);
    assert(accept_text(REPORT("0.8","','"))==1 && nc_view_selected()==2);
    assert(strstr(nc_view_note(),"65 -> 300 -> 44"));
    nc_view_select(7);
    req=nc_view_key(26,NULL);
    assert(req && strstr(req,"call: 2") && strstr(req,"seen: \"44\"") && strstr(req,"value: \"65\""));
    assert(accept_text("outcome: standing\nstand: 9\nformer: ','\nvalue: 'A'")==3);
    assert(accept_text(REPORT("0.8","'A'"))==1 && nc_view_selected()==7);
    assert(!nc_view_key(26,NULL));
    req=nc_view_key(2000,"-");
    assert(req && strstr(req,"call: 1") && strstr(req,"value: \"0.0\""));
    assert(accept_text("outcome: refused\ndiagnostic: \"a const place is not written\"")==-1);
    assert(strstr(nc_view_note(),"const") && nc_view_count()==8);
    nc_view_select(1);
    req=nc_view_key(1204,NULL);
    assert(req && strstr(req,"value: \"0.75\""));
    assert(accept_text("outcome: standing\nstand: 9\nformer: 0.8\nvalue: 0.75")==3);
    assert(accept_text(REPORT("0.9","'\\''"))==1 && !nc_view_key(26,NULL));
    nc_view_select(4);
    assert(!nc_view_key(13,NULL) && !nc_view_editing());
    nc_view_select(200);
    assert(nc_view_selected()==7);
    nc_view_key(13,NULL);
    nc_view_key(27,NULL);
    assert(!nc_view_editing());
    assert(accept_text("outcome: standing\nstand: 10\ncalls: call(number(1), method(")==-1);
    assert(nc_view_count()==8);
    assert(accept_text("outcome: running")==2 && nc_view_count()==0);
    assert(accept_text("outcome: finished\nvalue: 80")==4 && strstr(nc_view_headline(),"80"));
    assert(accept_text("outcome: failed\ndiagnostic: \"unknown\"")==4 && strstr(nc_view_note(),"unknown"));
    assert(accept_text("outcome: standing\nstand: 12\ncalls: call(number(12), method(F), "
                       "at(0), places(цена :float 1.5f, 水 :uint 45U, a :int 0))")==1);
    if (MB_CUR_MAX >= 4) {
        assert(!nc_view_hit(1,14) && nc_view_hit(1,15) && nc_view_hit(1,18));
        assert(!nc_view_hit(1,19)); /* the float suffix is the last cell */
        assert(!nc_view_hit(2,11) && nc_view_hit(2,12) && nc_view_hit(2,14));
        assert(!nc_view_hit(2,15));
    }
    assert(!nc_view_hit(3,9) && nc_view_hit(3,10) && !nc_view_hit(3,11));
    nc_view_reset();
    puts("PASS IDE view, calls, exact value, step, wheel, refusal, undo and stale value");
    return 0;
}
