import io
NL = chr(10)
rows = io.open('cards.tsv', encoding='utf-8', newline='').read().split(NL)
ten = {'assign_quoted_head_limit.lm2', 'assign_unknown_refused.lm2', 'assign_typed_unknown_refused.lm2',
       'colon_known_call_refused.lm2', 'colon_known_deref_refused.lm2', 'colon_known_literal_refused.lm2',
       'colon_known_name_refused.lm2'}
out = []
changed = 0
for r in rows:
    p = r.split(chr(9))
    if len(p) > 9 and p[8] == '10' and p[0].split('/')[-1] in ten:
        p[7] = ''
        p[9] = p[9] + ' Указание -39: ' + ('история: прежний лимит снят, новый пин не заводится.' if 'quoted_head' in p[0] else 'нативная игла — проверка нативного транслятора, маршрут недоступен; расхождение графового ответа — наблюдение.')
        r = chr(9).join(p)
        changed += 1
    out.append(r)
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(NL.join(out))
print('updated', changed)
# questions: close п.5 and п.6
t = io.open('questions.md', encoding='utf-8', newline='').read()
i5 = t.find('5. Лимит цитированной головы снят')
i6 = t.find('6. Маршруты отказов расходятся')
if i5 >= 0 and i6 >= 0:
    j6end = t.find(NL + NL, i6)
    if j6end < 0:
        j6end = len(t)
    block5 = t[i5:i6]
    block6 = t[i6:j6end]
    new5 = '5. ЗАКРЫТО указанием -39: снятый лимит цитированной головы — история («история: прежний лимит снят» в карточке), новый пин не заводится.' + NL
    new6 = '6. ЗАКРЫТО указанием -39 (не вопрос): нативные иглы — проверки нативного транслятора (окно закрыто); класс B с пометкой «нативная игла, маршрут недоступен», расхождение графового ответа — наблюдение.' + NL
    t = t[:i5] + new5 + new6 + t[j6end:]
    io.open('questions.md', 'w', encoding='utf-8', newline='').write(t)
    print('questions 5-6 closed')
import hashlib
print('cards.tsv', hashlib.sha256(io.open('cards.tsv','rb').read()).hexdigest())
print('questions.md', hashlib.sha256(io.open('questions.md','rb').read()).hexdigest())
