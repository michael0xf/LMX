# LMX Tool

Run `./lmx about` for the full MIT license, author, email and project website. This command works even without the graph.

Keep the executable, lmx.lmx, lmx.c and lmx.build together. The graph is needed to start the translator. Application builders also use the C source and the target options.

Run `./check` in a writable directory. It translates a small LMX program with the adjacent Tool, verifies its graph and generated C, and removes the temporary directory. It does not compile or execute the generated program.

To translate your own program, create an output folder and run `./lmx recipe.lm2 src program.lm2 output`. You need a C compiler for the next step.
