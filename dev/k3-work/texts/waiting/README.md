# A short sleep against a waking: the measure (texts, 23 December 2026)

The author, 23 December, of the note of 17 December («no waking»): «это не  решение , а я спросил у него "есть ли выигрыш", он сказал нет выигрыша. Но если есть -- делайте оптимально (доложи ему)».
And a minute later: «Это бвло типа решение 17 декабря, но оно было обсуловлено тем что опус сказал что выигрыша нет. Если есть ходв с ввигрышем -- делайте именно их».

`wait.c`, plain C and pthreads, `cc -O1`; the Mac of the author, 8 cores, BUSY (load 18): the order is sure, not the digits.

| | look and sleep 1 ms (as our lanes) | wait on a condition, woken by the post |
| --- | --- | --- |
| a letter there and back, three runs | 1640, 1749, 1701 us | 12.6, 13.6, 12.4 us |
| 10 Threads with nothing to do | 4.2 % of a core | not run |
| 100 | 35.5 % | not run |
| 500 | 250.7 % | 0.0 % |

Not measured: Linux, Windows (Sleep(1) may last a tick of the system there), our own mail with its real turn.
In the kernel: running_lane.lm2:68 sleeps 1 ms after every turn, also with a letter in the box; executor:234, parser_service:296, interpreter:2899, settle:78.
