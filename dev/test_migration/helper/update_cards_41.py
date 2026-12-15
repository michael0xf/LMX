import io
NL = chr(10)
upd = {
 ('11','declaration_site.lm2'): ('B', 'многофайловая строка (PARTS)',
  'Поправка -41: строка full-suite:243 исполняет ОБА файла как одну программу (PARTS); слияние в один текст убирает проверяемое (объявления в двух файлах). run_texts исполняет файлы отдельно — свойство пары не воспроизводится моими средствами. Переводы пары в drafts/declaration_site.lm2.dyn-parts и drafts/declaration_site_part.lm2.dyn-parts (обе области, вызов PartLastArea из главного).'),
 ('11','declaration_site_part.lm2'): ('B', 'многофайловая строка (PARTS)',
  'Поправка -41: часть пары declaration_site (PARTS). Перевод (PartLastArea) в drafts/declaration_site_part.lm2.dyn-parts; отдельно файлом не исполняется (run-651).'),
 ('09','absent_head_return_refused.lm2'): ('B', '',
  'Перенос по -40 (drafts/absent_head_return_refused.lm2.dyn-refusal). БАЗА (run-603): запуск отвечает 3 = черновик 3 (run-416) — интерпретатор не исполняет прежний текст (база 3); перевод не расходится. Нативная игла (full-suite:142) — маршрут нативного транслятора, недоступен (указание -39).'),
 ('11','common_numeric_array.lm2'): ('B', '',
  'Перенос по -40 (drafts/). БАЗА (run-603): 3 = черновик 3 (run-440) — интерпретатор не исполняет прежний текст (база 3); перевод не расходится. Array/INDEX-уровень ждёт решения.'),
 ('11','comma_boundary.lm2'): ('B', '',
  'Перенос по -40 (drafts/). БАЗА (run-603): 3, черновик (run-471): 5 — перевод РАСХОДИТСЯ с базой (черновик проходит дальше точки отказа базы); причина не установлена, перевод проверяется (указание -41, п.1).'),
 ('12','free_name_chain.lm2'): ('B', '',
  'Перенос по -40 (drafts/). БАЗА (run-603): 5 = черновик 5 (run-472) — интерпретатор не исполняет прежний текст (база 5); перевод не расходится. Свободные имена ждут решения.'),
 ('12','free_result_convert.lm2'): ('B', '',
  'Перенос по -40 (drafts/). БАЗА (run-603): 5, черновик (run-476): exit 82 — перевод РАСХОДИТСЯ с базой (указание -41, п.1); причина не установлена.'),
 ('12','free_graph_address.lm2'): ('B', '',
  'Перенос по -40 (drafts/). БАЗА (run-603): 3, черновик (run-498): 5 — перевод РАСХОДИТСЯ с базой (указание -41, п.1); причина не установлена.'),
 ('10','assign_typed_known.lm2'): ('B', '',
  'Перенос по -40 (drafts/). БАЗА (run-603): 4 = черновик 4 (run-505) — интерпретатор не исполняет прежний текст (база 4); перевод не расходится.'),
 ('10','call_throws_obligation.lm2'): ('B', '',
  'Перенос по -40 (drafts/). БАЗА (run-603): exit 81, черновик (run-520): 3 — перевод РАСХОДИТСЯ (указание -41, п.1). Повтор с корневой ссылкой @: target BadArea' + chr(92) + 'bad вместо области-обёртки — тоже 3 (run-644): форма корневой ссылки на тело в R0 ждёт решения.'),
 ('10','address_of_local.lm2'): ('B', '',
  'Перенос по -40 (drafts/). БАЗА (run-603): 3 = черновик 3 (run-521) — интерпретатор не исполняет прежний текст (база 3); перевод не расходится.'),
}
rows = io.open('cards.tsv', encoding='utf-8', newline='').read().split(NL)
out = []
changed = 0
for r in rows:
    p = r.split(chr(9))
    if len(p) > 9:
        key = (p[8], p[0].split('/')[-1])
        if key in upd:
            cls, q, note = upd[key]
            p[5] = cls
            p[7] = q
            p[9] = note
            r = chr(9).join(p)
            changed += 1
    out.append(r)
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(NL.join(out))
print('updated', changed)
import hashlib
print('cards.tsv', hashlib.sha256(io.open('cards.tsv','rb').read()).hexdigest())
