# Embedded LMX module loader

Run `./check about` to print the full MIT license, including the author, email and website. An application can request the same text with `lmx_loader_apply("about", NULL, NULL, NULL, 0, 0)`. The library writes it to standard output without using the network or a profile.

Run `./check` beside the library. This C host calls the embedded LMX self-check. It verifies the built-in signed list without contacting the network or reading a user profile.

Use lmx_loader.h from a C or C++ program. The library includes its full LMX graph. The two exports cover the loader only. Serialize calls in a single process. The example check.c uses the same interface.

To preview the local list call `lmx_loader_apply("list", NULL, NULL, NULL, 0, 0)`. To preview a local installation call `lmx_loader_apply("add", name, version, folder, 0, 0)`. Repeat with the final argument set to 1 after the user agrees. With `"remove"` supply the same name and version and a null folder. This interface never launches applications.
