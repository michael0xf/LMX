# Arena candidate generations, 21 December 2026

Candidate `42c8bff32`, snapshot BASE `f20f1280eabf1b8e1464acd68474194c9a53e4e6` with coder overlay. Python bootstrap generation 1 was limited to 1212 MiB by a temporary copy of the standard driver; later steps were already limited to 1212 MiB. Generation 2 and 3 C, native binaries and program texts are byte-for-byte equal. The driver completed with exit 0; generation 1 repeated its product (580.83 seconds, peak 185188 KiB).

```
checkout=/tmp/k3-work-terra-coder-fibo-20261221
commit=f20f1280eabf1b8e1464acd68474194c9a53e4e6
tcc_sha256=fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89
libatomic_sha256=d4a3c900a38ad280bb34003fbf8326fff53229d4bc4fc368bd48783b74680a36
step: --- generation 1 translated by the Python bootstrap: exit 0, the greatest resident set 535880 KiB, 267.19 s
step: --- generation 1 built by TinyCC (0 warnings): exit 0, the greatest resident set 38864 KiB, 0.69 s
step: --- generation 1 on the sources: the C of generation 2: exit 0, the greatest resident set 185320 KiB, 465.54 s
step: --- generation 2 built by TinyCC (0 warnings): exit 0, the greatest resident set 7804 KiB, 0.12 s
step: --- generation 2 on the sources: the C of generation 3: exit 0, the greatest resident set 169052 KiB, 61.18 s
step: --- generation 3 built by TinyCC (0 warnings): exit 0, the greatest resident set 7792 KiB, 0.13 s
generation2_c_sha256=b964119f984aec36dd6054e9f6f216b47dca01678a5d1d0da477ec6648797685
generation3_c_sha256=b964119f984aec36dd6054e9f6f216b47dca01678a5d1d0da477ec6648797685
generation2_binary_sha256=fb249d062211c8ffd2a9e9c2aa46ca33b53b4a5cd528d445541d66e12260e1fb
generation3_binary_sha256=fb249d062211c8ffd2a9e9c2aa46ca33b53b4a5cd528d445541d66e12260e1fb
verdict=GENERATIONS EQUAL
generation2_text_sha256=efa4a71209d6198c2cd53549c7bdd56e6c33df547b980aef04c12ff95fe4e8e2
generation3_text_sha256=efa4a71209d6198c2cd53549c7bdd56e6c33df547b980aef04c12ff95fe4e8e2
verdict_texts=THE TEXTS OF THE PROGRAM EQUAL
step: --- generation 1 AGAIN on the sources: exit 0, the greatest resident set 185188 KiB, 580.83 s
generation1_again_c_sha256=b964119f984aec36dd6054e9f6f216b47dca01678a5d1d0da477ec6648797685
generation1_again=REPEATS ITS PRODUCT
```
