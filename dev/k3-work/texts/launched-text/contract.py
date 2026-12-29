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
  "**One root startup, one execution mechanism (author clarification, 2026-11-23; that a launched text is no actor, the author, 2026-12-29).** The existing parent stub starts one actor, and that actor runs the launched text: a Message to the interpreter, executed once from its beginning as CODE, without DATA and without user actuals."),
 ("**Один запуск корня, один механизм исполнения (уточнение автора, 2026-11-23).** Программа всегда начинается с запуска её корня как обычного L3 Thread под существующим родителем-заглушкой. Этот корень исполняется с начала как CODE, без DATA и без пользовательских фактических аргументов.",
  "**Один запуск корня, один механизм исполнения (уточнение автора, 2026-11-23; о том, что запущенный текст не актор, — автор, 2026-12-29).** Существующий родитель-заглушка запускает один актор, и этот актор исполняет запущенный текст: Message интерпретатору, который исполняется один раз, с начала, как CODE, без DATA и без пользовательских фактических аргументов."),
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
print('a launched text is a Message, no actor')
