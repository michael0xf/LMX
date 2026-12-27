
#include <assert.h>
#define main original_copy_test
#include "copy_selftest.c"
#undef main
int main(void){
    MixaSelection s={0};
    assert(mixa_selection_init(&s)==0);
    assert(!mkdir("source",0700) && !mkdir("dest",0700));
    t_touch("source/one","written");
    assert(!mixa_selection_select(&s,"source"));
    t_reset();
    g_fail_at_call=2;
    g_fail_status=MIXA_SEL_WALK_STOP;
    assert(mixa_copy_run(&s,"dest",t_sink(),0)==MIXA_COPY_CANCELLED);
    assert(t_exists("dest/source/one") && mixa_selection_query(&s,"source"));
    t_touch("source/one","replacement");
    t_reset();
    assert(mixa_copy_run(&s,"dest",t_sink(),0)==MIXA_COPY_OK);
    char buf[32];
    assert(t_read_all("dest/source/one",buf,sizeof buf)==7 && !strcmp(buf,"written"));
    assert(t_count("F:one:104|")==1 && mixa_selection_query(&s,"source"));
    mixa_selection_release(&s);
    puts("cancel after write, conflict on retry, original output and selection retained OK");
    return 0;
}
