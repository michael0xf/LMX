/* LMX_SDL_MATH on a NC_SDL_CHECK window. The assertions inspect text and
   the actual plot area on the rendered canvas after ordinary SDL events. */
static unsigned nc_test_math_plot(void) {
    nc_test_assert(nc_plot && nc_plot_dst.w>0 && nc_plot_dst.h>0,"Math preview");
    unsigned sum=0;
    for (int y=0;y<nc_plot_dst.h;++y) {
        const Uint8 *base=(const Uint8 *)ui.canvas->pixels+(nc_plot_dst.y+y)*ui.canvas->pitch;
        const unsigned *row=(const unsigned *)base+nc_plot_dst.x;
        for (int x=0;x<nc_plot_dst.w;++x) sum=sum*31u+row[x];
    }
    return sum;
}
static int nc_test_math_divider(int kind) {
    for (int i=NC_OUTER+kind;i<NC_TRACKS;i+=NC_SPLITS)
        if (ui.tracks[i].visible) return ui.tracks[i].first;
    return 0;
}
static void nc_test_math(void) {
    static int phase;
    static unsigned preview[8];
    if (nc_test_has("Вычисление…")) return;
    static const char *const sample[]={
        "h :double 0.0","ω :double 2.01","ρ :double 28.0","α :double 137.50776",
        "α :double -1.4","left :double 2.8","α :double 4.0","m :double 5.0"
    };
    switch (phase) {
    case 0:
        nc_test_text("application: \"MATH\"");
        nc_test_key(SDLK_RETURN,0);
        break;
    case 1:
        if (!nc_test_has("Math.lmx")) return;
        nc_test_assert(!nc_plot && nc_test_has("Примеры") && nc_test_has(sample[0]) &&
                       nc_test_math_divider(3)>0 && !nc_test_math_divider(4),
                       "Half-size Math contains the editor and notes only");
        nc_test_key(SDLK_F3,0);
        break;
    case 2: case 3: case 4: case 5: case 6: case 7: case 8: case 9: {
        int i=phase-2;
        nc_test_assert(nc_test_has(sample[i]) && !nc_test_has("Проверьте") &&
                       nc_test_has("import: @Plot"),"Math IDE source and parameters");
        preview[i]=nc_test_math_plot();
        for (int j=0;j<i;j++)
            nc_test_assert(preview[i]!=preview[j],"Eight distinct Math plots");
        nc_test_key(SDLK_F11,0);
        static const char *const next[]={"2","3","4","5","6","7","8","1"};
        nc_test_text(next[i]);
        break;
    }
    case 10:
        nc_test_assert(nc_test_math_plot()==preview[0] && nc_test_has("note  # 4"),
                       "Menu selection restores the parabola");
        nc_test_key(SDLK_DOWN,0);
        nc_test_key(SDLK_END,0);
        nc_test_key(SDLK_BACKSPACE,0);
        nc_test_key(SDLK_BACKSPACE,0);
        nc_test_key(SDLK_BACKSPACE,0);
        nc_test_text("1");
        break;
    case 11:
        nc_test_assert(nc_test_has("note  # 1") && nc_test_has("Сравнить") &&
                       nc_test_math_plot()!=preview[0],"Edit in IDE updates the plot");
        nc_test_key(SDLK_F12,0);
        break;
    case 12:
        nc_test_assert(nc_test_math_plot()==preview[0] && !nc_test_has("Сравнить") &&
                       !nc_test_has("Сначала"),"Only active Math actions remain");
        nc_test_inner(3,8,NC_GRIP_DRAG);
        break;
    case 13:
        nc_test_assert(nc_test_math_divider(3)==8 && nc_test_has("Примеры") &&
                       nc_test_math_plot()==preview[0],
                       "Moving notes divider does not resize plot");
        nc_test_inner(4,30,NC_GRIP_DRAG);
        break;
    case 14:
        nc_test_assert(nc_test_math_divider(4)==30 && nc_plot_dst.x>=31*ui.cw &&
                       nc_test_has(sample[0]),"Resize Math graph");
        nc_test_key(SDLK_F5,0);
        break;
    case 15:
        nc_test_assert(nc_test_has("Syntax OK") && nc_test_has("Парабола") &&
                       !nc_test_has("Примеры") && nc_plot,"IDE syntax check keeps the graph");
        nc_test_key(SDLK_F4,0);
        break;
    case 16:
        nc_test_key(SDLK_F3,0);
        break;
    case 17:
        nc_test_assert(!nc_plot && nc_test_has("Примеры") && nc_test_has(sample[0]) &&
                       nc_test_math_divider(3)>0 && !nc_test_math_divider(4),
                       "Collapse hides the plot only");
        nc_test_key(SDLK_ESCAPE,0);
        break;
    case 18:
        nc_test_assert(!nc_plot && !nc_test_has("Math.lmx"),"Math close");
        puts("PASS Math IDE, eight plots, live parameters, reset, dividers and collapse");
        nc_test_key(SDLK_F10,0);
        break;
    default: nc_test_assert(0,"Math did not quit");
    }
    ++phase;
}
