import io
NL = chr(10)
B = chr(92)
upd = {
 ('11','formal_default_none_refused.lm2'): ('A', '',
  'Перенос по -40 (число строки — ожидаемый код, не вход): области EArea (int: x; int: y 7 — умолчание сохранено, правило 3), вызов EArea' + B + 'e(y := 3), корневые int: code 7 / if: / send: exit / return сохранены. RUN (run-393) --exit 7 PASS; отрицательный контроль --exit 81 ловит FAIL (run-396: exit 7, expected 81).'),
 ('10','data_field_top_and_nested_control.lm2'): ('A', '',
  'Перенос по -40: TopAndNestedArea (поле int: k 5 из обёртки данных — правило 3), ProbeD3cArea. RUN (run-440) --exit 7 PASS (12 = 5+5+2).'),
 ('10','declaration_site.lm2'): ('A', '',
  'Перенос по -40: парный файл declaration_site_part.lm2 включён в один текст (FirstArea + PartLastArea, одинаковые локали p в разных областях). RUN (run-450) --exit 7 PASS (5 и 2). Карточка declaration_site_part: содержимое части вошло в текст declaration_site.'),
 ('09','absent_head_return_refused.lm2'): ('B', '',
  'Перенос по -40 (drafts/absent_head_return_refused.lm2.dyn-refusal). RUN (run-416): запуск отвечает 3 — отказ результата (Structure вместо int) воспроизводится на выполнении графового маршрута. Нативная игла (full-suite:142: return value has incompatible type) — маршрут нативного транслятора, недоступен (указание -39); расхождение стадии — наблюдение.'),
 ('10','common_numeric_array.lm2'): ('B', '',
  'Перенос по -40 (drafts/). RUN (run-440): answered 3 — транспорт Array (запись по индексу сквозь @: формал) отказывает в графовом маршруте; прежний код 7 недостижим. Наблюдение записано; Array/INDEX-уровень ждёт решения.'),
 ('10','comma_boundary.lm2'): ('B', '',
  'Перенос по -40 (drafts/). RUN (run-471): answered 5 — ссылочный уровень @@:/ deref/индексы указателей на корне отказывает; прежний код 7 недостижим. Наблюдение записано.'),
 ('12','free_name_chain.lm2'): ('B', '',
  'Перенос по -40 (drafts/). RUN (run-472): answered 5 — голое имя quote в leaf не находит привязку по цепочке активаций (3/65/65 недостижимы). Наблюдение записано; свободные имена ждут решения.'),
 ('12','free_result_convert.lm2'): ('B', '',
  'Перенос по -40 (drafts/). RUN (run-476): exit 82 — неявный convert при возврате не поймал вызывающим (got != 1 на проверке 82). Механика доходит до выполнения; расхождение приёма convert записано наблюдением.'),
 ('12','free_graph_address.lm2'): ('B', '',
  'Перенос по -40 (drafts/). RUN (run-498): answered 5 — адрес свободного имени @ quote отказывает. Наблюдение записано; адресный уровень ждёт решения.'),
 ('10','assign_typed_known.lm2'): ('B', '',
  'Перенос по -40 (drafts/). RUN (run-505): answered 4 — повторная типизированная запись x := int: 5 отказывает в графовом маршруте. Наблюдение записано.'),
 ('10','call_throws_obligation.lm2'): ('B', '',
  'Перенос по -40 (drafts/). RUN (run-520): answered 3. Обязанность throws при call: TargetRef с @: target BadArea' + B + 'bad (правило 6), секции call/catch сохранены. Отказ/порядок расходится — наблюдение записано.'),
 ('10','address_of_local.lm2'): ('B', '',
  'Перенос по -40 (drafts/). RUN (run-521): answered 3 — чтение свободного имени \\quote в next_level отказывает (адресация @/@@ через свободное имя). Наблюдение записано; адресация и свободные имена ждут решения.'),
 ('10','composed_declares_structure.lm2'): ('B', 'правило 36 (Structure в теле метода)',
  'Причина «машинный вход 7» снята поправкой -40 (число строки — ожидаемый код). Реальная причина: составное объявление box: int: time В ТЕЛЕ метода — объявление Structure в CODE невозможно (правило 36), наблюдение box' + B + 'time недостижимо; корневая часть (holder/timeout/Outer) переводится записями @:, но текст частичный — ждёт решения о телах.'),
 ('12','free_held_model.lm2'): ('B', 'правило 38 (callable результат fn: () int)',
  'Причина «машинный вход 7» снята поправкой -40. Реальная причина: make_point возвращает вызываемое (fn: () int) с вложенным fn — сигнатурный маршрут (правило 38), @: held — удержанное вызываемое.'),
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
import collections, hashlib
for b in ('09','10','11','12'):
    c = collections.Counter(r.split(chr(9))[5] for r in out if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == b)
    print('batch', b, dict(c))
print('cards.tsv', hashlib.sha256(io.open('cards.tsv','rb').read()).hexdigest())
