#include <assert.h>
#include <stdio.h>
#include "stb_rect_pack.h"
int main(void) {
    stbrp_context context; stbrp_node nodes[8];
    stbrp_rect items[4]={{0,4,4,0,0,0},{1,4,4,0,0,0},{2,8,2,0,0,0},{3,8,2,0,0,0}};
    int i,j;
    stbrp_init_target(&context,8,8,nodes,8);
    assert(stbrp_pack_rects(&context,items,4)==1);
    for(i=0;i<4;++i) {
        assert(items[i].was_packed);
        assert(items[i].x+items[i].w<=8 && items[i].y+items[i].h<=8);
        for(j=0;j<i;++j) {
            assert(items[i].x+items[i].w<=items[j].x || items[j].x+items[j].w<=items[i].x ||
                   items[i].y+items[i].h<=items[j].y || items[j].y+items[j].h<=items[i].y);
        }
    }
    puts("stb-pack-atlas: ok"); return 0;
}
