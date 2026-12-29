# contract.py ROOT: a launched text is a Message to the interpreter and no actor; an actor repeats until `success := 1` (the author, 29 December 2026; dev/k3-actors/fable/SCRIPT-IS-A-MESSAGE-20261229.md, S1-S6;
# docs/DECISIONS.md #a-launched-text-is-a-message, #an-actor-repeats-until-success): the twins in docs/spec and their source. Laid after contracts232.sh. Then tools/build_semantics.py, the manifest, the checks
import sys,os
R=sys.argv[1]
def ed(f,L):
    p=os.path.join(R,f); s=open(p,encoding='utf-8',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
    for a,b in L:
        if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:110]))
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='').write(s.replace('\n',nl))
S='docs/spec/'
ed('provenance/semantics-book.md',[
 ("Once its environment and graph are ready, the program executes this structure from the beginning as an ordinary L3 Thread. This root entry is called **R0**;",
  "Once its environment and graph are ready, this structure is executed once, from the beginning. A launched text is not an actor: it is a Message to the interpreter, and the same holds when the text is translated. An actor appears only where the program creates one explicitly. The root of the launched text is called **R0**;"),
 ("После подготовки окружения и графа программа исполняет её с начала как обычный L3 Thread. Этот корневой вход называется **R0**;",
  "После подготовки окружения и графа она исполняется один раз, с начала. Запущенный текст — не актор: это Message интерпретатору, и то же верно, когда текст транслируется. Актор появляется только там, где программа создаёт его явно. Корень запущенного текста называется **R0**;"),
 ("The stub starts the root as any other actor and sends it the first Message, which carries the parameters of the launch as an LMX graph. The root declares",
  "The stub starts the actor that runs the text, as it would start any other actor, and sends it the first Message, which carries the parameters of the launch as an LMX graph. The root declares"),
 ("Заглушка запускает корень как любого другого актора и посылает ему первый Message с параметрами запуска в виде графа LMX. Корень не объявляет",
  "Заглушка запускает актор, который исполняет текст, как любой другой актор, и посылает ему первый Message с параметрами запуска в виде графа LMX. Корень не объявляет"),
 ("**One root startup, one execution mechanism (author clarification, 2026-11-23).** A program always starts by bringing up its root as an ordinary L3 Thread under the existing parent stub. That root executes from its beginning as CODE, without DATA and without user actuals.",
  "**One root startup, one execution mechanism.** A launched text is not an actor but a Message to the interpreter (the author, 2026-12-29). The existing parent stub starts an actor, and that actor runs the text once from its beginning as CODE, without DATA and without user actuals."),
 ("**Один запуск корня, один механизм исполнения (уточнение автора, 2026-11-23).** Программа всегда начинается с запуска её корня как обычного L3 Thread под существующим родителем-заглушкой. Этот корень исполняется с начала как CODE, без DATA и без пользовательских фактических аргументов.",
  "**Один запуск корня, один механизм исполнения.** Запущенный текст — не актор, а Message интерпретатору (автор, 2026-12-29). Существующий родитель-заглушка запускает актор, и тот исполняет текст один раз, с начала, как CODE, без DATA и без пользовательских фактических аргументов."),
 ("The stub sends the root the first Message with the parameters of the launch as an LMX graph: the words","The stub sends that actor the first Message with the parameters of the launch as an LMX graph: the words"),
 ("Заглушка посылает корню первый Message с параметрами запуска в виде графа LMX: слова","Заглушка посылает этому актору первый Message с параметрами запуска в виде графа LMX: слова"),
 ("R0 is an ordinary L3 Thread in this tree and has no functions unavailable to another L3 Thread by default.","The actor that runs a launched text is an ordinary L3 Thread in this tree and has no functions unavailable to another L3 Thread by default."),
 ("represents the upper element of the future WorldWideMix and connects to R0 through the ordinary parent mechanism;","represents the upper element of the future WorldWideMix and connects to that actor through the ordinary parent mechanism;"),
 ("An external host watchdog, not the frame or R0, applies","An external host watchdog, not the frame or that actor, applies"),
 ("R0 has no special child Array, alternate scheduling scheme, or numeric identity.","It has no special child Array, alternate scheduling scheme, or numeric identity."),
 ("R0 является обычным L3 Thread в этом дереве и по умолчанию не имеет функций, которых нет у другого L3 Thread.","Актор, который исполняет запущенный текст, — обычный L3 Thread в этом дереве и по умолчанию не имеет функций, которых нет у другого L3 Thread."),
 ("представляет верхний элемент будущего WorldWideMix и связывается с R0 обычным механизмом родителя;","представляет верхний элемент будущего WorldWideMix и связывается с этим актором обычным механизмом родителя;"),
 ("Внешний host-watchdog, а не каркас или R0, задаёт","Внешний host-watchdog, а не каркас или этот актор, задаёт"),
 ("Особого массива детей, иной схемы планирования или числовой идентичности для R0 нет.","Особого массива детей, иной схемы планирования или числовой идентичности у него нет."),
 ("If it has values to deliver, the stub sends the root an ordinary Message;","If it has values to deliver, the stub sends an ordinary Message to the actor that runs the text;"),
 ("The root starts through the same ordinary L3 Thread mechanism; subsequent","That actor starts through the same ordinary L3 Thread mechanism; subsequent"),
 ("Если ему есть что доставить, он отправляет корню обычное сообщение;","Если ему есть что доставить, он отправляет обычное сообщение актору, который исполняет текст;"),
 ("Корень запускается тем же обычным механизмом L3 Thread; последующая","Этот актор запускается тем же обычным механизмом L3 Thread; последующая"),
 ("Once `success` is set, the Message's main algorithm receives no next turn;","Once `success` is set, the Message's main algorithm receives no next turn. Until then the main algorithm of an actor is started again at every turn, from its ordinary entry: the end of its code ends the turn, not the actor;"),
 ("После установки `success` основной алгоритм Message не получает следующий такт;","После установки `success` основной алгоритм Message не получает следующий такт. До этого основной алгоритм актора запускается заново на каждом ходу, с обычного входа: конец его кода завершает ход, а не актор;"),
])
EN='''Program startup always starts R0 as an ordinary L3 Thread beneath the stub parent
and executes its CODE from the beginning.'''
NEW='''The stub parent starts an actor that runs the launched text. The text is no actor: it
is a Message to the interpreter, and its root, R0, executes once as CODE from the
beginning; the same holds when the text is translated.'''
ed(S+'CORE.md',[(EN,NEW),
 ("R0 is the root method of an L3 Thread under the supervising stub: it has no DATA","R0 is the root of the launched text, which an actor under the supervising stub runs once: it has no DATA"),
 ("R0 is an actor like any other; only the stub that starts it is different.","The text is a Message to the interpreter and no actor; the actor that runs it is an actor like any other, only the stub that starts it is different."),
 ("The stub starts the root as any\nother actor and sends it the first Message","The stub starts the actor that\nruns the text as any other actor and sends it the first Message")])
ed(S+'L1_spec_en.md',[(EN,NEW)])
ed(S+'L2_L3_CODING_INSTRUCTION.md',[("Startup always starts R0 as an ordinary L3 Thread beneath the stub parent and\nexecutes its CODE from the beginning.",NEW)])
ed(S+'implementation-notes.en.md',[("Startup always starts R0 as an ordinary L3 Thread beneath the stub parent and\nexecutes its CODE from the beginning.",NEW)])
ed(S+'implementation-notes.en.md',[("startup always executes R0 as an ordinary L3\nThread without DATA or user actuals.","a launched text is a Message\nto the interpreter and no actor, and its root, R0, executes once from the beginning,\nwithout DATA or user actuals.")])
ed(S+'LMX_semantics_guide.en.md',[("Startup always executes the root as an ordinary L3 Thread, without DATA or user actuals.","A launched program is not an actor: its text is a Message to the interpreter, which runs it once from the beginning, without DATA or user actuals."),
 ("A parent stub with values to deliver may send the root an ordinary Message.","A parent stub with values to deliver may send an ordinary Message to the actor that runs it.")])
ed(S+'L2_spec_en.md',[("user code sets `success = 1`, which suffices to stop a Thread at the turn boundary; the system sets it for a Thread that ends because its main algorithm came to its end without a failure, and never resets it to zero.",
  "only user code sets `success = 1`, which suffices to stop a Thread at the turn boundary; the system never resets it to zero and sets it only for a plain letter, at its delivery."),
 ("The stub starts the root as any\nother actor and sends it the first Message","The stub starts the actor that\nruns the text as any other actor and sends it the first Message")])
ed(S+'L2_spec_ru.md',[("`success = 1` устанавливается пользовательским кодом и достаточно для остановки Thread на границе хода; система ставит\nего Thread, который закончился потому, что его основной алгоритм дошёл до конца без отказа, и никогда не сбрасывает в нуль.",
  "`success = 1` устанавливает только пользовательский код, и этого достаточно для остановки Thread на границе хода; система\nникогда не сбрасывает его в нуль и ставит его только простому письму, при доставке."),
 ("Запуск программы всегда начинает R0 как обычный дочерний L3 Thread верхнего родителя-заглушки и исполняет его CODE с начала.","Верхний родитель-заглушка запускает актор, который исполняет запущенный текст. Сам текст — не актор, а Message интерпретатору: его корень, R0, исполняется один раз как CODE, с начала; то же верно, когда текст транслируется."),
 ("Заглушка запускает корень как любого другого актора и посылает ему первый Message","Заглушка запускает актор, который исполняет текст, как любой другой актор, и посылает ему первый Message")])
ed(S+'kernel-implementation.en.md',[(EN,NEW),
 ("Program startup always starts\nR0 as an ordinary L3 Thread beneath the stub parent, without DATA or user actuals, and executes\nits CODE from the beginning.","A launched text is a Message to the\ninterpreter and no actor: the stub parent starts an actor that runs it, and its root, R0, executes once as CODE\nfrom the beginning, without DATA or user actuals."),
 ("The stub starts the root as it would\nany other actor and sends it the first Message,","The stub starts the actor that runs the\ntext, as it would any other actor, and sends it the first Message,"),
 ("come to the root in its first Message, as described","come in the first Message to the actor that runs the text, as described"),
 ("The system does not yet set `success` when the main algorithm\ncomes to its end. The exit code is today the root's exit value.","The exit code is today the root's exit value. The main algorithm\nof an actor that a program created with `sys.thread` is not started again after it has returned: by the norm it is\nstarted at every turn until its own code sets `success := 1` ([norm](../../html/LMX_semantics.en.md#lifecycle)).")])
RU="Запуск программы всегда начинает R0 как обычный L3 Thread под родителем-заглушкой и исполняет его CODE с начала."
RNEW="Родитель-заглушка запускает актор, который исполняет запущенный текст. Сам текст — не актор, а Message интерпретатору: его корень, R0, исполняется один раз как CODE, с начала; то же верно, когда текст транслируется."
ed(S+'L1_spec_ru.md',[(RU,RNEW)])
ed(S+'implementation-notes.ru.md',[("Запуск всегда начинает R0 как обычный L3 Thread под родителем-заглушкой и исполняет его CODE с начала.",RNEW),
 ("запуск всегда исполняет R0 как обычный L3 Thread без DATA и пользовательских фактических аргументов.","запущенный текст — Message интерпретатору, а не актор, и его корень, R0, исполняется один раз, с начала, без DATA и пользовательских фактических аргументов.")])
ed(S+'LMX_semantics_guide.ru.md',[("Запуск всегда исполняет корень как обычный L3 Thread без DATA и пользовательских фактических аргументов.","Запущенная программа — не актор: её текст — это Message интерпретатору, и тот исполняет его один раз с начала, без DATA и пользовательских фактических аргументов."),
 ("Родитель-заглушка со значениями для доставки может отправить корню обычное сообщение.","Родитель-заглушка со значениями для доставки может отправить обычное сообщение актору, который её исполняет.")])
ed(S+'kernel-implementation.ru.md',[(RU,RNEW),
 ("Запуск программы всегда начинает R0 как обычный L3 Thread под родителем-заглушкой, без DATA и пользовательских фактических аргументов, и исполняет его CODE с начала.","Запущенный текст — Message интерпретатору, а не актор: родитель-заглушка запускает актор, который его исполняет, и корень текста, R0, исполняется один раз как CODE, с начала, без DATA и пользовательских фактических аргументов."),
 ("Заглушка запускает корень как любого другого актора и посылает ему первый Message","Заглушка запускает актор, который исполняет текст, как любой другой актор, и посылает ему первый Message"),
 ("Система ещё не ставит `success`, когда основной алгоритм дошёл до конца. Код выхода сегодня — выходное значение корня.","Код выхода сегодня — выходное значение корня. Основной алгоритм актора, который программа создала через `sys.thread`, после возврата заново не запускается: по норме он запускается на каждом ходу, пока его собственный код не поставит `success := 1` ([норма](../../html/LMX_semantics.ru.md#lifecycle)).")])
ed(S+'L2_spec_en.md',[("Program startup always starts R0 as an ordinary child L3 Thread of the top stub\nparent and executes its CODE from the beginning.","The top stub parent starts an actor that runs the launched text. The text is no actor: it is a\nMessage to the interpreter, and its root, R0, executes once as CODE from the beginning; the same\nholds when the text is translated.")])
ed('provenance/semantics-book.md',[("in the Root Thread's (`R0`) arena through","in the arena of the actor that runs the launched text through"),("в арене Root Thread (`R0`) тем же способом","в арене актора, который исполняет запущенный текст, тем же способом")])
# R0 is our word, and the contract gave it two meanings: the root of a text and «the first actor» (the author to fable_pc, 29 December). It stays the name of the root alone; where an actor was meant, an actor is said
ed('provenance/semantics-book.md',[
 ("For the initial lexically known module, R0's ownership of that arena gives process-long storage.","For the initial lexically known module, the ownership of that arena by the actor that runs the launched text gives process-long storage."),
 ("Для начального лексически известного модуля владение ареной R0 даёт срок хранения до завершения процесса.","Для начального лексически известного модуля владение этой ареной актором, который исполняет запущенный текст, даёт срок хранения до завершения процесса."),
 ("follows from explicit ownership and retention by R0, not from","follows from explicit ownership and retention by that actor, not from"),
 ("получается из явного владения и удержания R0, а не из","получается из явного владения и удержания этим актором, а не из"),
 ("R0 retains immutable independent branches of the initial module only because it owns","The actor that runs the launched text retains immutable independent branches of the initial module only because it owns"),
 ("R0 удерживает неизменяемые независимые ветви начального модуля только потому, что владеет","Актор, который исполняет запущенный текст, удерживает неизменяемые независимые ветви начального модуля только потому, что владеет"),
 ("This does not make R0 global storage.","This does not make that actor global storage."),
 ("Это не превращает R0 в глобальное хранилище.","Это не превращает этот актор в глобальное хранилище."),
 ("An ordinary L3 Thread can retain and use everything available to R0 when those values are supplied explicitly.","An actor can retain and use everything available to another actor when those values are supplied explicitly."),
 ("Обычный L3 Thread может хранить и использовать всё доступное R0, если эти значения переданы ему явно.","Актор может хранить и использовать всё, что доступно другому актору, если эти значения переданы ему явно.")])
ed(S+'LMX_semantics_guide.en.md',[("R0 is one particular Thread, not the only persistent","the actor that runs a launched text is one particular Thread, not the only persistent")])
ed(S+'LMX_semantics_guide.ru.md',[("R0 — один конкретный Thread, а не единственный","актор, который исполняет запущенный текст, — один конкретный Thread, а не единственный")])
ed(S+'REVIEW_NOTES.md',[("starts the root as an ordinary\nL3 Thread beneath the stub parent and executes its CODE from the beginning.","has the stub parent start\nan actor that runs the launched text. The text is a Message to the interpreter and no actor; its\nroot executes once as CODE from the beginning.")])
ed(S+'CORE.md',[('the parameters of the launch come to it in [the first Message](kernel-implementation.en.md#launch-and-exit), and the pointer','the parameters of the launch come in [the first Message](kernel-implementation.en.md#launch-and-exit) to the actor that runs it, and the pointer')])
# a path through `\\` is lawful in either direction (the author, 29 December, to fable_pc): one sentence after condition 3 of the builder
ed('provenance/semantics-book.md',[('before any code runs. A target that is not found is refused by words.','before any code runs. A target that is not found is refused by words. Such a target is reached by an explicit path, as in `@(\\cell)`: a path through `\\` is lawful in either direction (the author, 2026-12-29). A bare name declared later is not found: an unresolved word does not become a reference because a matching declaration appears later (7.1).')])
ed('provenance/semantics-book.md',[('до запуска любого кода. Если цель не нашлась, это отказ словами.','до запуска любого кода. Если цель не нашлась, это отказ словами. Такая цель достигается явным путём, как в `@(\\cell)`: путь через `\\` законен в любую сторону (автор, 29 декабря 2026 года). Голое имя, объявленное ниже, не находится: неразрешённое слово не становится ссылкой оттого, что подходящее объявление появилось позже (7.1).')])
ed('docs/spec/kernel-implementation.en.md',[('before any code runs; a target that is not found is refused by words.','before any code runs; a target that is not found is refused by words. Such a target is reached by an explicit path, as in `@(\\cell)`: a path through `\\` is lawful in either direction (the author, 2026-12-29). A bare name declared later is not found: an unresolved word does not become a reference because a matching declaration appears later (7.1).')])
ed('docs/spec/kernel-implementation.ru.md',[('до запуска любого кода; если цель не нашлась, это отказ словами.','до запуска любого кода; если цель не нашлась, это отказ словами. Такая цель достигается явным путём, как в `@(\\cell)`: путь через `\\` законен в любую сторону (автор, 29 декабря 2026 года). Голое имя, объявленное ниже, не находится: неразрешённое слово не становится ссылкой оттого, что подходящее объявление появилось позже (7.1).')])
# a declared `T :lmx` that a call does not pass is supplied at translation, and passing it is always lawful (the author, 29 December, to fable_pc; judged by fable_pc)
ed('provenance/semantics-book.md',[('The automatic input takes no position in an ordinary call.', 'The translator supplies it where the call does not pass it; a call may always pass it itself, in its position or by name: `identity(type(x) x)`, `identity(T := type(x), x)`.'), ('В обычном вызове автоматический вход позиции не занимает.', 'Транслятор подставляет его, если вызов не передал его сам; передать его явно можно всегда, на его месте или по имени: `identity(type(x) x)`, `identity(T := type(x), x)`.')])
# the rule of the kernel's code is no rule of the language (the author, 29 December: «это язык а не песочница», to fable_pc, whose sentences these are)
ed(S+'CORE.md',[('Threads share data only for reading: several Threads may read',"The kernel's Threads share data only for reading: several Threads may read"),
 ("[the author's words, 16 December 2026](../DECISIONS.md#mail-is-the-only-synchronisation)).","[the author's words, 16 December 2026](../DECISIONS.md#mail-is-the-only-synchronisation)).\nThis is how the kernel and our libraries are written. The language itself has synchronization tools: the mail is\nbuilt with them on L2, and a program may use them; a program that shares data between its Threads and writes it\ndoes so at its own risk, and the kernel neither tracks nor forbids it.")])
# two records of past days keep their words and get a note
N='uperseded on 2026-12-29: a launched text is a Message, no actor ([DECISIONS](../DECISIONS.md#a-launched-text-is-a-message))'
a='- Всегда запускается корень как обычный L3 Thread'; ed(S+'FABLE_CLARIFICATIONS.md',[(a,'- The next item is s'+N+'.\n'+a)])
a='**Ответы Fable сохранены в полном комплекте'; ed(S+'INTEGRATION_REPORT.md',[(a,'> What this page says of the launch is s'+N+'.\n\n'+a)])
print('a launched text is a Message, no actor')
