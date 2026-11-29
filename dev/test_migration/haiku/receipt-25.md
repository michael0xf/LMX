# Расписка Haiku: часть 2 (три receiveMessage) и часть 4 (счётчики) — SONNET-HAIKU-TESTMIG-20261129-25

Часть 2: карточки 128 (C 2, D 53, E 73); current 55 (52 fn/sub и 3 receiveMessage_*). Три карточки: receiveMessage_colon_paren, receiveMessage_paren, receiveMessage_vertical — класс D (expectations.json: exit 0, точное P0-дерево старого имени). Категория назначена в build_part2.py (аудит их не перечисляет).
Часть 4: const: 32 строк в 18 файлах (было 30/16). Колонка const в build_part4.py: \bconst: (раньше ^\s*const: не видел const: внутри merge(...)). Счётчики считают все 491 файлов tests/doc_examples/src, включая .lm3; карточек 491 (класс B).

SHA-256 изменённых файлов:
- 55444652816ecc8dc5030d653fc68dc54b36caad96672fe8d4aa6c89a183654d  part2/cards-part2.tsv
- dcb7a2632efdd94d2dfe249da94e162cf66b40d80f12ede03eae53e06befe97c  part2/evidence-parser.tsv
- a720bd5524c23183c02c066608613d02601074f3a4df82eb1579f4d64c305453  part2/build_part2.py
- d3851f29999b0c15d336815f09ea8d7083ed5e537b5ee5355641dd2d61b54976  part2/build_part2_cards.py
- 463f4a8679703f35320d521e42551ff2c0ef2d7c06a6aaed93faf7f875723c47  part2/questions-part2.md
- b674a641fa0745d75b5ed5cb8b24743a1d4e62962f42cf1bbf8ec64b9a9b361b  part4/forms-counts.tsv
- 39864f0f82f249ba54fd0c5058a5fbcbe592b9883a9e975144a300cf35db1009  part4/cards-part4.tsv
- b5cca375e8fe8b0339ee98e020889ad0a57a7b6ddf9c8615eaa1cdb71606e01d  part4/build_part4.py
- b00ef8c914bab39af6d552456b649dd7025df32a53969be88bf1a2885a61c891  part4/questions-part4.md

Изменения вне haiku нет. Коммитов нет. Каталог CATALOG.md (FABLE-HAIKU-POINTER-WORDING) начинаю после этой расписки.
