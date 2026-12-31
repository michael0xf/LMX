#include "sdl_selection.h"
/* Optional, real Vim in a PTY. Only SDL events reach Commander. */
static void nc_test_text(const char *s) {
    SDL_Event e={0};
    e.type=SDL_EVENT_TEXT_INPUT;
    e.text.text=s;
    nc_test_assert(SDL_PushEvent(&e),"push text");
}
static int nc_test_vim(void) {
    static int stage,tries;
    static char size[80];
    if (!getenv("LMX_SDL_VIM")) return 0;
    if (++tries>90) {
        fprintf(stderr,"Vim stage %d expected %s\n",stage,size);
        SDL_SaveBMP(ui.canvas,"failure.bmp");
        nc_test_assert(0,"Vim output timeout");
    }
    switch (stage) {
    case 0:
        nc_test_text(!strcmp(getenv("LMX_SDL_VIM"),"vim")?
            "terminal: \"vim -Nu NONE -i NONE -n ../probe.txt\"":
            "terminal: \"vi -Nu NONE -i NONE -n ../probe.txt\""); break;
    case 1:
        nc_test_key(SDLK_RETURN,0); break;
    case 2:
        if (!nc_test_has("mix-probe")) return 1;
        nc_test_assert(ui.panels && nc_test_has("example.lmx"),"PTY opens in the invoking pane");
        nc_test_key(SDLK_F3,0); break;
    case 3:
        if (!nc_test_has("mix-probe") || nc_test_has("example.lmx")) return 1;
        nc_test_key(SDLK_RETURN,SDL_KMOD_ALT); break;
    case 4:
        if (!nc_test_has("mix-probe") || !nc_test_has("example.lmx")) return 1;
        if (nc_test_selection()) return 1;
        nc_test_text(":set lines? columns?"); break;
    case 5:
        nc_test_key(SDLK_RETURN,0); break;
    case 6:
        snprintf(size,sizeof size,"columns=%d",ui.cols/2-1);
        if (!nc_test_has(size)) return 1;
        /* Menu, prompt and footer surround the two panels. Each
           panel also has a title, two navigation rows and an action bar. */
        snprintf(size,sizeof size,"lines=%d",ui.rows-3-4);
        if (!nc_test_has(size)) return 1;
        nc_test_key(SDLK_RETURN,0); break;
    case 7:
        if (!nc_test_has("mix-probe")) return 1;
        nc_test_key(SDLK_TAB,SDL_KMOD_CTRL); break;
    case 8:
        nc_test_assert(!ui.editor && nc_test_has("mix-probe"),"file side focus");
        nc_test_key(SDLK_DOWN,0); break;
    case 9:
        nc_test_key(SDLK_TAB,SDL_KMOD_CTRL); break;
    case 10:
        nc_test_assert(ui.editor==2,"child focus");
        nc_test_assert(SDL_SetWindowSize(ui.window,684,920),"resize Vim");
        SDL_SyncWindow(ui.window);
        break;
    case 11:
        if (!ui.stacked || !nc_test_has("Panel") || !nc_test_has("mix-probe")) return 1;
        nc_test_text(":set lines? columns?"); break;
    case 12:
        nc_test_key(SDLK_RETURN,0); break;
    case 13:
        snprintf(size,sizeof size,"columns=%d",ui.cols);
        if (!nc_test_has(size)) return 1;
        snprintf(size,sizeof size,"lines=%d",(ui.rows-5)/2-4);
        if (!nc_test_has(size)) return 1;
        nc_test_key(SDLK_RETURN,0); break;
    case 14:
        if (!nc_test_has("mix-probe")) return 1;
        nc_test_text("iVim漢"); break;
    case 15:
        if (!nc_test_has("Vim漢mix-probe")) return 1;
        nc_test_key(SDLK_ESCAPE,0); break;
    case 16:
        nc_test_key(SDLK_RETURN,SDL_KMOD_ALT); break;
    case 17:
        if (!nc_test_has("Vim漢mix-probe") || nc_test_has("example.lmx")) return 1;
        nc_test_text(":q!"); break;
    case 18:
        nc_test_key(SDLK_RETURN,0); break;
    case 19:
        if (ui.editor || !nc_test_has("example.lmx")) return 1;
        nc_test_assert(SDL_SetWindowSize(ui.window,1152,720),"restore window");
        SDL_SyncWindow(ui.window);
        puts("PASS Vim PTY beside files, focus, two sizes, UTF-8, expand and return");
        break;
    case 20:
        if (!nc_test_has("Left")) return 1;
        break;
    default: return 0;
    }
    tries=0; ++stage;
    return 1;
}
