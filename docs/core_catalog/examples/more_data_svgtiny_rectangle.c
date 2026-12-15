#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <svgtiny.h>

int main(void)
{
    const char svg[] = "<svg xmlns='http://www.w3.org/2000/svg' width='100' height='50'><rect x='1' y='2' width='10' height='20' fill='red'/></svg>";
    struct svgtiny_diagram *diagram = svgtiny_create();
    assert(diagram != NULL);
    assert(svgtiny_parse(diagram, svg, strlen(svg), "file:///rectangle.svg", 100, 50) == svgtiny_OK);
    assert(diagram->width == 100 && diagram->height == 50 && diagram->shape_count == 1);
    assert(diagram->shape[0].fill == svgtiny_RGB(255, 0, 0));
    assert(diagram->shape[0].path_length > 0 && diagram->shape[0].path[0] == svgtiny_PATH_MOVE);
    svgtiny_free(diagram);
    puts("SVG 100 x 50: one red rectangle path");
    return 0;
}
