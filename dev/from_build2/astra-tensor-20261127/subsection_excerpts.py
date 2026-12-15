from pathlib import Path
p=Path('docs/spec/TENSOR_EXPRESSIONS.md')
s=p.read_text('utf-8')
for h,body in [
 ('## 3. Единый модификатор depth','Запись `.(2)op` проходит две внешние логические оси Array и передаёт оставшуюся ячейку базовой операции. Явный `.(0)op` задаёт максимальную глубину. При отсутствии модификатора действует default выбранного профиля.'),
 ('## 9. Поэлементное присваивание `:=` и присваивание срезу `.:`','Группа мест принимает результат через `(a b c) := f()`. Если справа Array, `:=` требует совпадения форм. Запись в срез через `.:` сначала согласует правую часть с фиксированной формой назначения по правилам broadcast. Скаляр может заполнить выбранные места.')]:
 assert s.count(h+'\n\n')==1
 s=s.replace(h+'\n\n',h+'\n\n'+body+'\n\n',1)
p.write_bytes(s.encode())
p=Path('tools/lmx_dev/tests/test_services.py')
s=p.read_text('utf-8')
mark='        answer = index.search("then")'
assert s.count(mark)==1
s=s.replace(mark,'''        for topic, examples in (("tensor.depth", (".(2)op", ".(0)op")),
                                ("tensor.assignment", ("(a b c) := f()", ".:", "broadcast"))):
            with self.subTest(topic=topic):
                answer = index.search(topic)
                self.assertEqual(answer["status"], "found", answer)
                for example in examples:
                    self.assertIn(example, answer["text"])
'''+mark,1)
p.write_bytes(s.encode())
