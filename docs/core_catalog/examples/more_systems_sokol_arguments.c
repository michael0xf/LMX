#define SOKOL_ARGS_IMPL
#include <assert.h>
#include <stdio.h>
#include "sokol_args.h"
#include <string.h>

int main(void) {
    char program[] = "viewer", width[] = "width=640", sync[] = "vsync=true";
    char *args[] = {program, width, sync};
    sargs_desc config = {0};
    config.argc = 3;
    config.argv = args;
    sargs_setup(&config);
    assert(sargs_isvalid());
    assert(strcmp(sargs_value("width"), "640") == 0);
    assert(sargs_boolean("vsync"));
    assert(strcmp(sargs_value_def("title", "Preview"), "Preview") == 0);
    assert(!sargs_exists("title"));
    sargs_shutdown();
    puts("Sokol args: width=640; vsync=true; title=Preview");
    return 0;
}
