# throws and capacity timing (mac-haiku for examples, item 79; 2 January 2027)

Tool: build/examples/gx3/3/lmx (examples', read only). Products built by the same route as the probes (recipe, gcc, root call `Bench.run()`), each run three times under `/usr/bin/time -l`, the count is "instructions retired". Programs: programs/ (texts in the message to examples).

| program | runs | median |
|---|---|---|
| p0_empty (the loop, n alternating 4 and 8) | 163.2 M, 160.9 M, 160.7 M | 160,864,685 |
| p0c_empty_total (the same loop with total := total + 16) | 194.0 M, 191.4 M, 191.5 M | 191,456,794 |
| p1_resize (sys.resize(xs, n) in the loop, 10^7) | 32.15 G, 32.24 G, 32.21 G | 32,206,368,549 |
| p2_resize_method (the same through Grow with throws, caller in catch) | 32.33 G, 32.31 G, 33.91 G | 32,325,388,771 (third run is an outlier) |
| p3_capacity (total += sys.capacity(xs), 10^7) | 6.320 G, 6.318 G, 6.320 G | 6,319,718,950 |
| p4_capacity_method (the same through Cap with throws, caller in catch) | 6.471 G, 6.471 G, 6.472 G | 6,471,230,895 |

Differences (medians, over 10^7 iterations):
- resize direct, p1 - p0: 32,045,503,864 (about 3,205 per call)
- resize via throws method, p2 - p0: 32,164,524,086
- method overhead, p2 - p1: 119,020,222 (about 12 per call; p2 spread is 1.6 G, so this number is the least certain)
- capacity direct, p3 - p0c: 6,128,262,156 (about 613 per call)
- capacity via throws method, p4 - p0c: 6,279,774,101 (about 628 per call)
- method overhead, p4 - p3: 151,511,945 (about 15 per call; spread 1 M, the most certain)
