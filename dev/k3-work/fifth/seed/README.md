# seed/ — the C snapshot that starts a self-build

`seed/linux/lmx.c` is the C of generation 2 of the last accepted self-build of the kernel, for Linux LP64, and
`seed/linux/lmx.lmx` beside it is the text of that kernel's graph, which the binary compiled from the C reads at its
start. With them and a C compiler a clean clone builds the kernel's tool; the tool then translates the sources of
`src/`, and what it writes is these two files again.

    sh tools/build_from_seed.sh          # in WSL Ubuntu; exit 0 and «SEED REPRODUCES ITSELF»

The script compiles the seed, runs the tool on `src/`, compares its product (the C and the text) with the seed byte for byte, compiles
that product and does it once more. It needs no `build/`, no Python and nothing of a former line.

The C compiler is `$CC` (`tcc` where it is not named). The project's checks use TinyCC 0.9.27, the package
`tcc 0.9.27+git20200814.62c30a4a-1` of Ubuntu jammy, unpacked without installing:

    apt-get download tcc
    dpkg-deb -x tcc_0.9.27+git20200814.62c30a4a-1_amd64.deb ~/.local/opt/lmx-tcc-jammy/root

The seed is refreshed after every accepted full self-build on WSL, in one commit with `src/`
([rule](../AGENT_RULES.md#full-builds-on-wsl)). A seed for another target comes when the target is a field of the
recipe.

The other folders here (`base/`, `c/`, `headers/`, `rt0/`, the rest of `linux/`, the two `.tsv`) are the seed of the former
L2 line. Nothing of the kernel reads them; they leave together with the bootstrap translator.
