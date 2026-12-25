# mac-sonnet: очередь (24 декабря 2026)

1. Массивы интерпретатора (список mac-opus): 12 из 17 верны; `@[]T` как указатель (array_assign, arrays_family, array_pointer, root_book_p_e099, view_slots) остаётся отказом — нужны записи-указатели на Array;
   array_literal: список как актуал входа `[]int`.
2. ПОСЛЕ массивов (mac-opus, от opus, не сегодня): docs/core_catalog/tools/test_type_source_links.py, 5 красных из 22 (`.venv/lmx-dev/bin/python -B -m unittest test_type_source_links` из той папки).
   Четыре ждут прежней записи объявления (`ts :@timespec`, `roots :@[]double_complex`, `const: algs :@@@char` в исходниках, тест ищет `@timespec: ts`). Пятый: method_links 0 вместо 1.
   Сначала ответить: находит ли сам инструмент (render_type_table.py, build_site_index.py adapter_source_links) объявления в новой записи? Да — устарел тест, править тест; нет — на сайте потеряны ссылки, править инструмент и пересобрать страницы. Пятый тем же вопросом. Поиск мест — mac-finder. Правка tools/ и docs/core_catalog идёт к opus через mac-opus, вместе с индексом сайта.
