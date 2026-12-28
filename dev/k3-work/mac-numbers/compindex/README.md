# compindex: `a[i][j]` over computed axes

`a :[n][3]int`, `a[1][2] := 6`: refused «an index with an outside value (not a size) is not written yet». The strides are read from the local description as the program runs.

    python3 -B compindex/apply.py TREE        (over release 228, after arrayq/ and strides/; walk.lm2)
