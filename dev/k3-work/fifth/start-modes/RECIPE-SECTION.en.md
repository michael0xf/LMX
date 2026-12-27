**Build recipe.** The build tool is called as `lmx recipe.lm2 SRC program.lm2 OUT`. `SRC` is the folder of sources and `OUT` the folder for the result. The smallest recipe is a `product` and an empty `checks`:

```lmx
recipe:
    product: "lmx.c"
    checks:
```

The whole program can stand in `program.lm2`:

```lmx
Hello:
    return: int
    run:
        return: 7
Hello\run()
```

The tool writes `OUT/lmx.c` and `OUT/lmx.lmx` beside it. Compile the program under the same name without the ending (`lmx.c` → `lmx`) and keep `lmx.lmx` beside it: the program reads that text when it starts. On Linux:

```sh
cc -O1 -o OUT/lmx OUT/lmx.c -pthread -D_GNU_SOURCE -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -latomic -lm
```

This program ends with code 7.

| Word | What it says | Without it |
| --- | --- | --- |
| `product` | The name of the C file the tool writes. | Required: the recipe is refused. |
| `checks` | The checks of the build; the body may be empty. | Required: the recipe is refused. |
| `program` | The folders inside `SRC` with the modules of the program. | The whole program is taken from `program.lm2`. |
| `packages` | The kernel packages the program needs, such as `door mcp`. | No package is connected. |
| `components` | The folders of the kernel's own sources: this is how a kernel is built. | The program is translated on top of the kernel that the tool holds. |
| `catalogue` | The name of the file of catalogue rows beside the product; `whole` after the name adds the kernel's methods. | No catalogue is written. |
| `targets` | Compiler switches and libraries per branch of `os:`; they go to `lmx.build` beside the product. | The product is written for every platform, and there is no `lmx.build`. |
| `start` | The start mode: `full` or `compact`. | The tool decides whether the program needs the kernel's graph. |

**Start mode.** With `start: full` the product holds the kernel's whole graph and reads its whole text; the release of LMX Commander is built this way. With `start: compact` the product starts by its own text, and the tool refuses by words a program that needs the kernel's graph, naming the method where it is asked. With no word a program that does not need the kernel's graph starts by its own text, and the others hold it whole.
