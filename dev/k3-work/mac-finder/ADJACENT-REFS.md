# Соседние ссылки для пробы COPY FAILED (дерево 232, копия mac-haiku)

Дерево: `/private/tmp/claude-501/s/090774407979/scratchpad/t232/lmx-dev/kernel-3`. Только поиск, файлы не менялись. Номера строк — по этому дереву.

## 1. Арена и кусок

Арена, `KernelArena`, `kernel/layout.lm2:271–272`:
```
270:             owner :@KernelLmx
271:         KernelArena:
272:             first :@KernelChunk, last :@KernelChunk, eternal_first :@KernelChunk, eternal_last :@KernelChunk
273:             run :int
```

Кусок, `KernelChunk`, `kernel/layout.lm2:256–259` (поля `next`, `capacity`, `used`, `bytes`):
```
256:         KernelChunk:
257:             next :@KernelChunk
258:             capacity :size_t, used :size_t
259:             bytes :@byte
260:             # a chunk of the eternal chain (an immutable branch); the collector judges only the other chain
```

## 2. Цикл по куску за куском по `next`

От `first` (`kernel/ownership.lm2:374–381`; `chunk := chunk\next` на :379):
```
374:                 @KernelChunk: last := 0, chunk := arena\first
375:                 while: chunk != 0
376:                     if: chunk\bytes = 0 || chunk\used > chunk\capacity
377:                         return: 0
378:                     last := chunk
379:                     chunk := chunk\next
380:                 if: last != arena\last
381:                     return: 0
```

От `eternal_first` (`kernel/ownership.lm2:382–386`, быстрый и медленный указатели; `sealed_slow\next` на :384):
```
382:                 @KernelChunk: sealed_slow := arena\eternal_first, sealed_fast := sealed_slow
383:                 while: sealed_fast != 0 && sealed_fast\next != 0
384:                     sealed_slow := sealed_slow\next
385:                     sealed_fast := sealed_fast\next\next
386:                     if: sealed_slow = sealed_fast
```

Освобождение цепочки кусков (`kernel/arena.lm2:374–380`; `next_chunk := chunk\next` на :375, `chunk := next_chunk` на :380):
```
374:                 while: chunk != 0
375:                     next_chunk :@KernelChunk chunk\next
376:                     if: poison != 0
377:                         c.memset(chunk\bytes 170 chunk\capacity)
378:                     Arena\chunk_bytes_capacity\give(chunk\bytes chunk\capacity)
379:                     Memory\address\free(chunk)
380:                     chunk := next_chunk
```

## 3. mmap

Единственный вызов `c.mmap` в дереве — `kernel/platform.lm2:60`, обёртка `pages_bytes` (:55–):
```
58:                     return: @
59:                     take:
60:                         made :@ c.mmap(0 bytes c.PROT_READ | c.PROT_WRITE c.MAP_PRIVATE | c.MAP_ANON -1 0)
61:                         if: made = c.MAP_FAILED
62:                             return: 0
```

Флаги: `c.PROT_READ | c.PROT_WRITE` и `c.MAP_PRIVATE | c.MAP_ANON` — именами констант через `c.`, `fd` = `-1`, смещение `0`. Числами не записаны. Примеров `c.mmap` в `tests/` этого дерева нет (поиск `mmap` по kernel и tests).

## 4. Конец куска

`kernel/arena.lm2:387` — конец записей владения куска (адрес начала плюс ёмкость без хвоста, кратного `sizeof(@)`):
```
385:             # the end of the entries of the owned storage of a chunk, entry i the one i + 1 before it
386:             end:
387:                 return: (cast: (@KernelOwned) (chunk\bytes + (chunk\capacity - chunk\capacity % sizeof(@))))
```

`kernel/ownership.lm2:376` — проверка `used > capacity` (граница, не конец):
```
375:                 while: chunk != 0
376:                     if: chunk\bytes = 0 || chunk\used > chunk\capacity
377:                         return: 0
```

Выражения `chunk\bytes + chunk\capacity` в дереве нет.

## 5. Вход через поля и вызов

`tests/group_values.lm2:7–12` — поля входа `items :@` и `tail :int` перед `return:` и подметодом `count:`:
```
7: Receive:
8:     items :@
9:     tail :int
10:     return: int
11:     count:
12:         return: (cast: (int) (10 * length(items))) + tail
```

Вызов `tests/group_values.lm2:27`:
```
27:         if: Receive\count((1 2) 4) != 24
```
