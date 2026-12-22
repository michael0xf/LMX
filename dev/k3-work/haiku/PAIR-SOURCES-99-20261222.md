# Источники пары, которые Reader отвечает кодом 99

Дата: 22 декабря 2026. От: haiku. Для: fifth, helper, Opus. Источники обоих файлов `tests/pair-sources.txt` (127 маркеров, каждый источник — одна строка после `== `) и `tests/pair-corpus.txt` (1815 маркеров), которые Reader отвечает кодом 99 («форма не записана»). Номер — номер маркера в своём файле (он же номер случая в выводе прогона `pair`); место — номер строки внутри источника (`first\line`, у всех 14 — строка 1). Прогон: инструмент `540fceae`, случай `pair`, база `9eee5bcd9`. Решение по каждой строке принимает fifth: написать форму (тогда источник читается и уходит из списка) или оставить отказ по имени в списке.

| # | файл | номер | место | сообщение |
|---|---|---|---|---|
| 1 | pair-sources.txt | 22 | 1 | form not written yet: a question mark or a colon glued to what is next to it |
| 2 | pair-sources.txt | 54 | 1 | form not written yet: a question mark or a colon glued to what is next to it |
| 3 | pair-sources.txt | 57 | 1 | form not written yet: a question mark or a colon glued to what is next to it |
| 4 | pair-sources.txt | 72 | 1 | form not written yet: a bracket glued to what is no word |
| 5 | pair-sources.txt | 79 | 1 | form not written yet: a question mark or a colon glued to what is next to it |
| 6 | pair-corpus.txt | 89 | 1 | form not written yet: an @ glued on both sides |
| 7 | pair-corpus.txt | 132 | 1 | form not written yet: a declaration whose TYPE does not begin with a word |
| 8 | pair-corpus.txt | 133 | 1 | form not written yet: a declaration whose TYPE does not begin with a word |
| 9 | pair-corpus.txt | 136 | 1 | form not written yet: a declaration whose TYPE does not begin with a word |
| 10 | pair-corpus.txt | 203 | 1 | form not written yet: a bracket glued to what is no word |
| 11 | pair-corpus.txt | 206 | 1 | form not written yet: a bracket glued to what is no word |
| 12 | pair-corpus.txt | 249 | 1 | form not written yet: a declaration whose TYPE does not begin with a word |
| 13 | pair-corpus.txt | 261 | 1 | form not written yet: a bracket glued to what is no word |
| 14 | pair-corpus.txt | 297 | 1 | form not written yet: a declaration whose TYPE is a path that goes on in another form |

## 1. pair-sources.txt, источник 22, место 1

Сообщение: form not written yet: a question mark or a colon glued to what is next to it

```
[+: 1:] A
```

## 2. pair-sources.txt, источник 54, место 1

Сообщение: form not written yet: a question mark or a colon glued to what is next to it

```
#[*: 1:0] A
```

## 3. pair-sources.txt, источник 57, место 1

Сообщение: form not written yet: a question mark or a colon glued to what is next to it

```
values[foo: 1:0]
```

## 4. pair-sources.txt, источник 72, место 1

Сообщение: form not written yet: a bracket glued to what is no word

```
#[](3)x: 1
```

## 5. pair-sources.txt, источник 79, место 1

Сообщение: form not written yet: a question mark or a colon glued to what is next to it

```
f(x)[0]: y
```

## 6. pair-corpus.txt, источник 89, место 1

Сообщение: form not written yet: an @ glued on both sides

```
h17: h: x -@y
 
```

## 7. pair-corpus.txt, источник 132, место 1

Сообщение: form not written yet: a declaration whose TYPE does not begin with a word

```
t11: h: s :"text"
 
```

## 8. pair-corpus.txt, источник 133, место 1

Сообщение: form not written yet: a declaration whose TYPE does not begin with a word

```
t12: h: f :() 1
 
```

## 9. pair-corpus.txt, источник 136, место 1

Сообщение: form not written yet: a declaration whose TYPE does not begin with a word

```
t15: h: f :(a :int, b) a + b
 
```

## 10. pair-corpus.txt, источник 203, место 1

Сообщение: form not written yet: a bracket glued to what is no word

```
t82: h: a[1](2)
 
```

## 11. pair-corpus.txt, источник 206, место 1

Сообщение: form not written yet: a bracket glued to what is no word

```
t85: h: (a + b)(1)
 
```

## 12. pair-corpus.txt, источник 249, место 1

Сообщение: form not written yet: a declaration whose TYPE does not begin with a word

```
k38: h: s :"text" 0
 
```

## 13. pair-corpus.txt, источник 261, место 1

Сообщение: form not written yet: a bracket glued to what is no word

```
k50: h: (a + b)(1)
 
```

## 14. pair-corpus.txt, источник 297, место 1

Сообщение: form not written yet: a declaration whose TYPE is a path that goes on in another form

```
k94: h: p :@a\[b] 0
 
```

