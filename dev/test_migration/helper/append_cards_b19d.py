import io, hashlib, os
NL = chr(10)
b = open('cards.tsv','rb').read()  # fresh from disk per -48
rows = b.decode('utf-8').split(NL)
B = chr(92)
new_cards = []
def card(path, sha, exp, cls, areas, q, batch, note):
    new_cards.append((path, sha, 'selfbuild/inputs.list + graph-full', exp, 'fn/sub/collector - helper, ручной перенос', cls, areas, q, note))
G = 'selfbuild/tests/graph/'
card(G+'declaration_site_overlap.lm3','hash_ov',G+'declaration_site_overlap.expected','B','(история, в drafts/) Observed; DeclarationArea; BareArea','правило 45/29 (история: прежний отказ на повтор x)','19',
 'ИСТОРИЯ по -56: прежний отказ 3 — отказ на ПОВТОР x (формал и int: x 100); правила 29/45 — новое затеняет старое. Мой контроль к тому же убирал две причины сразу (дубликат и чтение declaration\\data\\x — стена частей fn давала 3 отдельно); контроль обязан отличаться только названной причиной, вторая правка — отдельно с обоснованием независимости (как в declare_place_call). Текст в drafts/.')
card(G+'declarg_a07_named_off_position_then_unnamed.lm3','ca2c99f8222902653e8e198cc580f07733587771d854f524214492bc706acd42',G+'declarg_a07_named_off_position_then_unnamed.expected','A','Observed; HArea','','19',
 'Негативный воспроизведён: БАЗА 5 = черновик 5 (run-2197) — именованный мимо позиции выключает счётчик; безымянный после отказывает. КОНТРОЛЬ (-55): .control — только y := 4: exit 0, seen 34 (run-2224). Класс A с контролем.')
card(G+'declarg_a07c_form_after_off_position.lm3','609966070fd9555bcd8be3394d2149df882c0e03b38398f04f1671839a9108d0',G+'declarg_a07c_form_after_off_position.expected','A','Observed; ProducerArea; HArea','','19',
 'Негативный воспроизведён: БАЗА 5 = черновик 5 (run-2197) — та же причина A07 (форма после именованного мимо позиции). Контроль — как у a07 (формы без смещения проходят: a03c-семья). Класс A.')
card(G+'declarg_a08_both_named_reversed.lm3','b0cb56057ad7d81e6585f3976046bac66c201b78ab04bee32c93221b09705ff9',G+'declarg_a08_both_named_reversed.expected','A','Observed; HArea','','19',
 'БАЗА: 0 (не исполняется). Перевод (run-2198) --exit 0 PASS: seen 54, calls 0 = .expected ТОЧНО (два именованных в обратном порядке допустимы). Правило 48.')
card(G+'declarg_a08c_reversed_with_form.lm3','9f5ebcf1deea7c9d3c12e54af877796e2364a87e76bdc85e265fdf12076e175c',G+'declarg_a08c_reversed_with_form.expected','B','(пример в drafts/) Observed; ProducerArea; HArea','допуск объявления-аргумента (reversed + form)','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (живая, golden 54); черновик (run-2198): 4, seen 0 — расхождение: допуск отказывает при форме в обратном порядке. Наблюдение записано.')
card(G+'declarg_a16_ordinary_call_stays_call.lm3','9f64842482a71e7c1215576f86e9d25a34c43e2cd36627c3d20a28f59eaa2405',G+'declarg_a16_ordinary_call_stays_call.expected','A','Observed; ProducerArea; HArea','','19',
 'БАЗА: 0 (не исполняется). Перевод (run-2198) --exit 0 PASS: seen 74, calls 1 = .expected ТОЧНО (обычный вызов в фактических остаётся вызовом). Правило 48.')
card(G+'declarg_a16c_producer_call_not_a_form.lm3','8f3a00cc24207fb6e3add85f3cf56d7334852b0a0b493069a2691ba5f733d757',G+'declarg_a16c_producer_call_not_a_form.expected','A','Observed; ProducerArea; HArea','','19',
 'БАЗА: 0 (не исполняется). Перевод (run-2200) --exit 0 PASS: seen 7, calls 1 = .expected (вызов producer не форма). ПРИЗНАНИЕ: первый черновик содержал выдуманное тело g (a*10+b вместо return: b) — расхождение 17 против золотого 7 поймано прогоном, тело исправлено по источнику. Урок: тело читается из источника, не конструируется.')
card(G+'declarg_fn_arguments_keep_contract.lm3','be2a21c7c16f7bc19ca8e0ba483f542990bfb223837da0f60888b04b050d8745',G+'declarg_fn_arguments_keep_contract.expected','B','(пример в drafts/) Observed; ProducerArea; HArea','контракт fn при int(x producer()) в данных','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 5; черновик (run-2197): 0 — отказ НЕ воспроизведён. Причина: форма int(x producer()) в данных fn — маршрут правила 36/27. Наблюдение записано.')
card(G+'declarg_int_by_outer_name.lm3','0f085f21d2cfc3b3722af2dac0a0b5eef3652c659b971c7b7bbf57d607fb49e9',G+'declarg_int_by_outer_name.expected','B','(пример в drafts/) Observed; ProducerArea; HArea','допуск b := int(b producer())','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 5; черновик (run-2197): 4 — расхождение кода. Причина: приём b := int(b producer()) — маршрут правила 45/32. Наблюдение записано.')
card(G+'declarg_outer_name_literal_length.lm3','e5224281e561cf8cbb38923609772e156325f1242fd4d46c0a47bbbfad40fa4d',G+'declarg_outer_name_literal_length.expected','B','(пример в drafts/) Observed; ProducerArea; HArea','допуск it := int(it 5)','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (живая, golden 4); черновик (run-2198): 4, seen 0 — расхождение. drafts/.')
card(G+'declarg_outer_name_same_inner.lm3','1cfa012d23cf94f300f84665f62815d0c9b5ce755cbb0aa83b31e9b7b6298355',G+'declarg_outer_name_same_inner.expected','B','(пример в drafts/) Observed; ProducerArea; HArea','допуск it := int(it producer())','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (живая, golden 4); черновик (run-2198): 4, seen 0 — расхождение. drafts/.')
card(G+'declarg_same_name_by_position.lm3','6e05560b22bd4e48432efc892a171f70100bcee16db649f2bf4301a3f2e998d5',G+'declarg_same_name_by_position.expected','B','(пример в drafts/) Observed; ProducerArea; HArea','допуск int: b producer() (то же имя)','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (живая, golden 6); черновик (run-2198): 4, seen 0 — расхождение. drafts/.')
card(G+'declarg_same_name_then_positional.lm3','b4d451781a9a588a463652f0ff2ab4183d793ed3296836c8953e8c6162337e56',G+'declarg_same_name_then_positional.expected','B','(пример в drafts/) Observed; ProducerArea; HArea','допуск int: b producer(); 4','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (живая, golden 4); черновик (run-2198): 4, seen 0 — расхождение. drafts/.')
count = 0
paths_now = set()
for r in rows:
    p = r.split(chr(9))
    if len(p) > 2 and p[0] and not p[0].startswith('#'):
        paths_now.add(p[0])
for c in new_cards:
    if c[0] not in paths_now:
        rows.append(chr(9).join(c))
        count += 1
for f in ['declarg_a08c_reversed_with_form','declarg_fn_arguments_keep_contract','declarg_int_by_outer_name','declarg_outer_name_literal_length','declarg_outer_name_same_inner','declarg_same_name_by_position','declarg_same_name_then_positional']:
    src = os.path.join(r'C:\Nyasha_Planet\LMX\dev\test_migration\helper\batches\19\selfbuild\tests\graph', f + '.lm2')
    dst = r'C:\Nyasha_Planet\LMX\dev\test_migration\helper\drafts' + chr(92) + f + '.lm2.dyn-refusal'
    if os.path.exists(src):
        os.replace(src, dst)
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(NL.join(rows))
print('appended', count)
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
print('control bytes:', bad if bad else 'NONE')
import collections
c2 = collections.Counter(r.split(chr(9))[5] for r in b2.decode('utf-8').split(NL) if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '19')
print('batch 19:', dict(c2))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
