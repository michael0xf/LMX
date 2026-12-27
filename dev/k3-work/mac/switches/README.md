# The switches of a product (mac, 27 December 2026, for 227 with cut A over 226)

`-Werror=implicit-function-declaration` alone is not enough for one text of switches:
- TinyCC 0.9.28rc takes it and stops at an undeclared name (run);
- TinyCC 0.9.27 does not know `-Werror=NAME`: `set_flag` strips `no-` and compares the rest with its five names, so it is ignored without a word, and nothing is an error (read in `libtcc.c` of the tag `release_0_9_27`, not run);
- the other form, `-Wno-error` and then `-Werror=implicit-function-declaration`, is worse there: `-Wno-error` clears the one error flag of 0.9.27 and the last switch is ignored.

So `apply.py` keeps `-Werror` and takes out the two warnings gcc 11 gives by itself: `-Wno-error=format-security -Wno-error=unused-result`. TinyCC 0.9.27 ignores both and still stops; 0.9.28rc and clang stop at an undeclared name and build a thunk (run on the Mac). gcc 11 was not run here: it is the judge, by `tests/switch_thunk.lm2` and `check_cc.sh`.
