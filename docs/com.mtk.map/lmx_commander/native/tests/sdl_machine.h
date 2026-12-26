/* tests/machine_sdl.py supplies a real, independent WWM owner. Wait for
 * the next frame after each asynchronous action, not a fixed time delay. */
static void nc_test_machine(void) {
    static int stage;
    /* A pending request pumps SDL faster than an idle panel. Bound the
       wait by elapsed time regardless of frame count or network speed. */
    static Uint64 deadline;
    Uint64 now=SDL_GetTicks();
    if (!deadline) deadline=now+30000;
    if (now>=deadline) {
        fprintf(stderr,"SDL machine stage %d\n",stage);
        nc_test_assert(0,"remote panel did not reach the expected frame");
    }
    switch (stage) {
    case 0:
        if (!nc_test_has("near.txt") || !nc_test_has("local.txt")) return;
        nc_test_key(SDLK_F2,SDL_KMOD_ALT);
        break;
    case 1:
        if (!nc_test_has("Places")) return;
        /* Windows lists local drives first. The sole test owner is last. */
        nc_test_key(SDLK_END,0);
        break;
    case 2:
        nc_test_key(SDLK_RETURN,0);
        break;
    case 3:
        if (!nc_test_has("desk:/") || !nc_test_has("order.lmx")) return;
        nc_test_assert(nc_test_has("near.txt") && !nc_test_has("local.txt"),"Alt+F2 right side");
        nc_test_key(SDLK_DOWN,0);
        break;
    case 4:
        nc_test_key(SDLK_F3,0);
        break;
    case 5:
        if (!nc_test_has("SDL-728")) return;
        nc_test_assert(!nc_test_has("near.txt") && nc_test_has("order.lmx"),"remote F3 opposite");
        nc_test_key(SDLK_ESCAPE,0);
        break;
    case 6:
        if (!nc_test_has("near.txt") || !nc_test_has("desk:/")) return;
        nc_test_key(SDLK_HOME,0);
        break;
    case 7:
        nc_test_key(SDLK_DOWN,0);
        break;
    case 8:
        nc_test_key(SDLK_F4,0);
        break;
    case 9:
        if (!nc_test_has("Edit  ") || !nc_test_has("SDL-728")) return;
        nc_test_text("# правка");
        break;
    case 10:
        nc_test_key(SDLK_RETURN,0);
        break;
    case 11:
        if (!nc_test_has("Edit *") || !nc_test_has("# правка")) return;
        nc_test_key(SDLK_F2,0);
        break;
    case 12:
        if (!nc_test_has("SAVE")) return;
        nc_test_text("y");
        break;
    case 13:
        if (!nc_test_has("Saved")) return;
        nc_test_key(SDLK_ESCAPE,0);
        break;
    case 14:
        if (!nc_test_has("near.txt") || !nc_test_has("order.lmx")) return;
        nc_test_key(SDLK_HOME,0);
        break;
    case 15:
        nc_test_key(SDLK_DOWN,0);
        break;
    case 16:
        nc_test_key(SDLK_F5,0);
        break;
    case 17:
        if (!nc_test_has("Y Confirm")) return;
        nc_test_text("y");
        break;
    case 18:
        if (!nc_test_has("Done")) return;
        nc_test_key(SDLK_F10,0);
        break;
    default:
        nc_test_assert(0,"remote F10");
    }
    ++stage;
    deadline=0;
}
