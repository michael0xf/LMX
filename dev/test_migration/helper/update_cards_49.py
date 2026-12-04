import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read()  # fresh from disk per -48
t = b.decode('utf-8')
rows = t.split(NL)
out = []
changed = 0
for r in rows:
    p = r.split(chr(9))
    if len(p) > 9:
        name = p[0].split('/')[-1]
        if name == 'graph_call_word.lm2':
            p[9] = p[9].replace('формал @: word char -> @char: word (правило 12)',
                                'формал @: word char СОХРАНЯЕТСЯ той же записью (правило 48, поправка -49: @char: word отказывает и годному кандидату; правило 12 — только форма с кандидатом)')
            r = chr(9).join(p)
            changed += 1
        elif name == 'callable_data_shadow.lm2':
            p[9] = p[9] + ' Правило 48 (-49): чтения main' + chr(92) + 'data' + chr(92) + 'X заменяются путём main_case' + chr(92) + 'X, вложенный метод — в DATA до тела; одна запись Observed. Основной блокировщик (уровни данных запуска, правило 18) остаётся.'
            r = chr(9).join(p)
            changed += 1
        elif name in ('computed_data_refused.lm2', 'computed_self_refused.lm2'):
            p[9] = p[9] + ' Правило 48 (-49): чтения main' + chr(92) + 'data' + chr(92) + 'X — путями main_case' + chr(92) + 'X; основной блокировщик (call: Made Step — правило 30) остаётся.'
            r = chr(9).join(p)
            changed += 1
        elif name == 'c6_effect_in_expression.lm3':
            p[9] = p[9] + ' Правило 48 (-49) подтверждает: формал @: s без кандидата сохраняется той же записью.'
            r = chr(9).join(p)
            changed += 1
    out.append(r)
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(NL.join(out))
print('updated', changed)
# byte guard per -48
b = open('cards.tsv','rb').read()
bad = [byte for byte in set(b) if byte < 32 and byte not in (9, 10, 13)]
print('control bytes:', bad if bad else 'NONE')
print('cards.tsv', hashlib.sha256(b).hexdigest())
