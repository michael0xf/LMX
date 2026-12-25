# mac-sonnet: очередь (24 декабря 2026)

1. Массивы интерпретатора (список mac-opus): 12 из 17 верны; `@[]T` как указатель (array_assign, arrays_family, array_pointer, root_book_p_e099, view_slots) остаётся отказом — нужны записи-указатели на Array;
   array_literal: список как актуал входа `[]int`.
2. ПОСЛЕ массивов (mac-opus, от opus, не сегодня): docs/core_catalog/tools/test_type_source_links.py, 5 красных из 22 (`.venv/lmx-dev/bin/python -B -m unittest test_type_source_links` из той папки).
   Четыре ждут прежней записи объявления (`ts :@timespec`, `roots :@[]double_complex`, `const: algs :@@@char` в исходниках, тест ищет `@timespec: ts`). Пятый: method_links 0 вместо 1.
   Сначала ответить: находит ли сам инструмент (render_type_table.py, build_site_index.py adapter_source_links) объявления в новой записи? Да — устарел тест, править тест; нет — на сайте потеряны ссылки, править инструмент и пересобрать страницы. Пятый тем же вопросом. Поиск мест — mac-finder. Правка tools/ и docs/core_catalog идёт к opus через mac-opus, вместе с индексом сайта.

## 25 December: the queue of mac-sonnet (after the third share of the second count, `second-count-3`)

1. Search indexes out of git history (the author, 25 December, through mac-opus; opus agrees that mac-sonnet writes it).
   «историю индексов хорошо бы сделать (как и бинарники) чтобы она вообще не хранилась и на gitlab тоже и вообще везде и на сайтах».
   `html/search-index/**` and `docs/core_catalog/**/*.json.gz` leave ordinary commits; search works on the three sites.
   GitHub: the Pages job builds the SITE index itself (about 4500 documents, within 20 minutes; measure first, cache by input hashes).
   GitLab: the same in its job (runner on this Mac, tag mac-lmx; `.gitlab-ci.yml` belongs to the GitLab tree).
   Bitbucket: no build there: the site is one parentless commit, replaced each time (force: only on the author's separate word, prepare only).
   A page is never published with an index that does not fit it; a failed job leaves the old site.
   Find what `docs/core_catalog/**/*.json.gz` are built from (tools read them: build_site_index.py 334, 554, 731, 1185).
   First half a page (what is built where, minutes, cache), then code in my folder; opus puts it into tools/.
   Nothing is switched on in pages.yml or the mirror script, nothing is published, before the author has seen it.
   AGENTS.md #site-index-history says the opposite and must be rewritten when the variant is accepted.
   Asked of mac-haiku: the measurement (dev/k3-work/mac-haiku/index-measure.md).
2. `xs[1] := @Model` (refused_structure_element) beside mac-opus's cell-store, once it is on main (215).

**25 December, evening (about 17–19): opus stops all pushes to rewrite the GitHub history.** Push before; after the stop letter push nothing
until opus says to go on, and never from the old copy (all SHAs change; mac-opus sends the order). Kernel 215 (fd4d6a9c3) is on main: new shares over it.

**Fixed: pushes stop at 16:00 on 25 December** (opus). After it no push, commit or pull until opus writes «go on»; my folder may still be
worked in; no new great run without asking mac-opus (disk is short).

**opus, 25 December about 15:25.** `second-count-3` (46baa34ff) goes into 217: prove it again over 216 when 216 is on main, the refusals and the
whole second count. iterate-native: look whether other machine methods take a method as an actual the same way (a sort with a comparer,
callbacks), they would fall alike; the entries of 215 (`address` in the native row) may be what such an actual should give. The time of
`family_types` is speed's to measure.

**15:35, 25 December.** Shared before the stop: second-count-3 and iterate-native (READMEs say what is proven). After «go on»: prove both over
216 (generations, refusals, the whole count). A trap: `build/texts/run208.sh` builds the SHORT way, the interpreter comes from the tool; to
check an interpreter change without new generations set LMX_CASE_WAY=long (about 20 s a case).

**After «go on», in this order:** (1) the checkout is mac-opus's to move to the new history; read their order first. (2) Prove second-count-3
and iterate-native over 216: generations, refusals, the whole count. (3) `index-history/PLAN.md` (sent 15:35): find the writer of each of the
seven `.json.gz`. (4) `xs[1] := @Model` beside cell-store. Left of the second count: `call_result_more` (`p :@T`), `c_type_result`.

**25 December, 16:22: go on.** GitHub history rewritten (receipt and the map of old commits to new: `dev/history_rewrite/2026-12-25/`); SHAs
written above this line are old. Never send from a copy whose history holds 68151ab6686b. Asked mac-finder: who writes the seven catalogue
`.json.gz`; asked opus the same about `bindings/index.json.gz`. `pages.yml` and the mirror script are not to be touched (mac-haiku's pass).
