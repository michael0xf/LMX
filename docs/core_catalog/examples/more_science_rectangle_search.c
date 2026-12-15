#include <assert.h>
#include <stdio.h>
#include "rtree.h"
#include "more_science_spatial_match.h"

int main(void)
{
    struct rtree *tree=rtree_new();
    assert(tree!=NULL);
    double amin[2]={0,0},amax[2]={1,1},bmin[2]={3,3},bmax[2]={4,4};
    double qmin[2]={0.5,0.5},qmax[2]={1.5,1.5};
    int first=7,second=9,result[2]={0,0};
    assert(rtree_insert(tree,amin,amax,&first));
    assert(rtree_insert(tree,bmin,bmax,&second));
    assert(rtree_count(tree)==2);
    rtree_search(tree,qmin,qmax,more_science_spatial_match,result);
    assert(result[0]==1 && result[1]==7);
    rtree_free(tree);
    puts("R-tree: 2 objects; query matched ID 7");
    return 0;
}
