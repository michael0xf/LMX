    # 3. the self-build of the layout of src/: what the refresh of seed/linux and src/ takes
    if [ "$code" = 0 ]; then
        ready=1
        if ! sh "$W/tree/tools/layout_src.sh" "$W/tree/lmx-dev/kernel-3" "$W/src" > "$run/layout.log" 2>&1; then
            red "the layout of src/: $(head -n 3 "$run/layout.log" | tr '\n' ' ' | cut -c1-200) (layout.log)"; ready=0
        else
            tool="$W/gens/b/3/lmx"
            # product 1: written by the tool of the flat tree; product 2: by product 1's binary; product 3: by product 2's binary.
            # Each is written with the same four arguments; the binary of products 1 and 2 is compiled from its C as product 1 was.
            for i in 1 2 3; do
                mkdir -p "$W/laid$i"
                if ! ( cd "$W/laid$i" && ulimit -v $((1212 * 1024)) && exec timeout 1800 "$tool" "$W/src/tool/recipe.lm2" "$W/src/kernel" "$W/src/tool/tool-program.lm2" "$W/laid$i" ) > "$run/laid$i.log" 2>&1; then
                    red "the self-build of the layout: product $i is not written (laid$i.log)"; ready=0; break
                fi
                if [ $i != 3 ]; then
                    . "$W/tree/tools/lmx_dev/target_row.sh"
                    lmx_target "$W/laid$i/lmx.build" "$ATOMIC"
                    $CC $CFLAGS -o "$W/laid$i/lmx" "$W/laid$i/lmx.c" $LIBS > "$run/laid$i.cc.log" 2>&1 || { red "the self-build of the layout: product $i is not compiled"; ready=0; break; }
                    tool="$W/laid$i/lmx"
                fi
            done
            if [ $ready = 1 ]; then
                # product 1 against product 2 is a note only: it names the lines that differ, and is not a red line
                if cmp -s "$W/laid1/lmx.c" "$W/laid2/lmx.c"; then say "- product 1 and product 2 of the layout: the same C"
                else
                    diff "$W/laid1/lmx.c" "$W/laid2/lmx.c" > "$run/laid1-laid2.diff"
                    say "- note, not red: product 1 and product 2 of the layout differ in $(grep -c '^<' "$run/laid1-laid2.diff") changed line(s) of the C, at $(grep -a '^[0-9]' "$run/laid1-laid2.diff" | paste -sd' ') (laid1-laid2.diff)"
                fi
                # product 2 against product 3, whole files and nothing masked: the red and green test
                if cmp -s "$W/laid2/lmx.c" "$W/laid3/lmx.c" && cmp -s "$W/laid2/lmx.lmx" "$W/laid3/lmx.lmx"; then say "- the self-build of the layout of src/ has its fixed point (product 2 = product 3, whole files); its C sha256 $(sha256sum < "$W/laid2/lmx.c" | cut -c1-16)"
                    # the flat tree and the layout give two C texts of one kernel: the page says by what they differ, and
                    # holds it to that: with every number written alike, the two have the same lines in another order
                    if ! cmp -s "$W/gens/b/3/lmx.c" "$W/laid2/lmx.c"; then
                        lines=$(diff "$W/gens/b/3/lmx.c" "$W/laid2/lmx.c" | grep -c '^<')
                        # (the second line names the checksum of the program's text, which goes with that order: it is left out)
                        flat=$(sed -e '2s#^/\* text .* \*/$#/* text */#' -e 's/[0-9][0-9]*/N/g' "$W/gens/b/3/lmx.c" | LC_ALL=C sort | sha256sum)
                        laid=$(sed -e '2s#^/\* text .* \*/$#/* text */#' -e 's/[0-9][0-9]*/N/g' "$W/laid2/lmx.c" | LC_ALL=C sort | sha256sum)
                        if [ "$flat" = "$laid" ]; then say "- the C of the flat tree and of the layout differ in $lines lines by the order of the files: includes, typedefs, slot numbers of the root"
                        else red "the C of the flat tree and of the layout differ in $lines lines, and not by the order of the files alone"; fi
                    fi
                else
                    diff "$W/laid2/lmx.c" "$W/laid3/lmx.c" > "$run/laid2-laid3.diff"; cmp "$W/laid2/lmx.lmx" "$W/laid3/lmx.lmx" >> "$run/laid2-laid3.diff" 2>&1
                    red "the self-build of the layout: product 2 and product 3 differ, whole files (laid2-laid3.diff)"; ready=0
                fi
            fi
        fi
    else
        ready=0
    fi

