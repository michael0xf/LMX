/* Feed events through the same native C interface as the two file devices. */
#include <assert.h>
static int stage, active, visible = 3, loads, moved, closed;
static int panel_open(void) { return 1; }
static int panel_rows(void) { return visible; }
static void panel_begin(int side) { active = side; }
static void panel_draw(int side, int top, int focus)
{
    static const int frames[][5] = {
        /* active, left top/focus, right top/focus */
        {0, 0,0, 0,0}, {0, 0,3, 0,0}, {0, 0,4, 0,0},
        {1, 0,4, 0,0}, {1, 0,4, 0,1}, {0, 0,5, 0,1},
        {0, 0,0, 0,1}, {0, 2,7, 0,1}, {0, 4,7, 0,1},
        {0, 4,7, 0,1}, {0, 0,0, 0,1}, {0, 0,0, 0,1},
        {0, 0,-1, 0,1}
    };
    assert(stage < (int)(sizeof(frames)/sizeof(*frames)));
    assert(active == frames[stage][0]);
    assert(top == frames[stage][1 + 2*side]);
    assert(focus == frames[stage][2 + 2*side]);
}
static void panel_end(void) { }
static int panel_list(int side, int index)
{
    ++loads;
    if (side) {
        assert(index == -3 || index == -1);
        return 2;
    }
    if (stage == 6) assert(index == 4);
    if (stage == 10) assert(index == -2);
    if (stage == 12) return 0;
    return 8;
}
static int panel_event(int *side, int *index)
{
    static const int keys[] = {14,2,9,6,15,16,6,0,20,11,19,12,18};
    if (stage == 4 || stage == 5) { *side = 0; *index = 9 - stage; }
    if (stage == 7) visible = 2;
    return keys[stage++];
}
static int panel_action(int key, int side, int index)
{
    assert(side == 0);
    if (key == 20) { assert(index == 7); ++moved; return 1; }
    assert(key == 19 && index == 0);
    return 0;
}
static void panel_close(void)
{
    assert(!closed++ && stage == 13 && loads == 8 && moved == 1);
    puts("LMX panels: OK");
}
