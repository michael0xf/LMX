# Две формы LMX для 24 сценариев с примерами на Haskell

Таблица показывает число непробельных символов полного исходника. Для Haskell в объём входят модули приложения и их собственные зависимости. Для LMX обе формы включают объявления и Throws. Размер аналогии виден в таблице, но не входит в сумму полных пар.

| Сценарий | Процедурный LMX | Функциональный LMX | Haskell | Статус | Соотношение форм |
| --- | ---: | ---: | ---: | --- | --- |
| [H01](haskell_comparision/H01_comparision.md) | 197 | 197 | 256 | complete_pair | same_minimal_form |
| [H02](haskell_comparision/H02_comparision.md) | 239 | 209 | 332 | related_analogy | distinct |
| [H03](haskell_comparision/H03_comparision.md) | 507 | 242 | 137 | complete_pair | distinct |
| [H04](haskell_comparision/H04_comparision.md) | 264 | 208 | 162 | complete_pair | distinct |
| [H05](haskell_comparision/H05_comparision.md) | 281 | 273 | 362 | related_analogy | distinct |
| [H06](haskell_comparision/H06_comparision.md) | 227 | 167 | 67 | complete_pair | distinct |
| [H07](haskell_comparision/H07_comparision.md) | 395 | 395 | 582 | related_analogy | same_minimal_form |
| [H08](haskell_comparision/H08_comparision.md) | 136 | 136 | 285 | related_analogy | same_minimal_form |
| [H09](haskell_comparision/H09_comparision.md) | 307 | 307 | 569 | related_analogy | same_minimal_form |
| [R01](haskell_comparision/R01_comparision.md) | 200 | 199 | 293 | related_analogy | distinct |
| [R02](haskell_comparision/R02_comparision.md) | 100 | 100 | 192 | related_analogy | same_minimal_form |
| [R03](haskell_comparision/R03_comparision.md) | 240 | 240 | 568 | related_analogy | same_minimal_form |
| [R04](haskell_comparision/R04_comparision.md) | 405 | 405 | 514 | related_analogy | same_minimal_form |
| [R06a](haskell_comparision/R06a_comparision.md) | 218 | 218 | 909 | related_analogy | same_minimal_form |
| [R06b](haskell_comparision/R06b_comparision.md) | 170 | 170 | 911 | related_analogy | same_minimal_form |
| [R07](haskell_comparision/R07_comparision.md) | 186 | 186 | 217 | related_analogy | same_minimal_form |
| [R09](haskell_comparision/R09_comparision.md) | 201 | 201 | 454 | related_analogy | same_minimal_form |
| [A01](haskell_comparision/A01_comparision.md) | 148 | 148 | 486 | related_analogy | same_minimal_form |
| [V02](haskell_comparision/V02_comparision.md) | 227 | 160 | 146 | complete_pair | distinct |
| [V03](haskell_comparision/V03_comparision.md) | 327 | 317 | 459 | complete_pair | distinct |
| [V04](haskell_comparision/V04_comparision.md) | 159 | 159 | 257 | complete_pair | same_minimal_form |
| [V05](haskell_comparision/V05_comparision.md) | 632 | 632 | 885 | complete_pair | same_minimal_form |
| [M01](haskell_comparision/M01_comparision.md) | 99 | 99 | 425 | complete_pair | same_minimal_form |
| [M05](haskell_comparision/M05_comparision.md) | 51 | 51 | 289 | related_analogy | same_minimal_form |
| **Всего полных пар (9)** | 2639 | 2181 | 2794 | | |

Совпадающие формы используют один исходник. В таблице у каждого стиля своя колонка. Статус исполнения LMX остаётся `NOT_RUN`.

Таблицу обновляет [генератор Haskell](haskell_comparision/tools/rebuild.py).
