# PI07. Построение шаблонов и операции над regex-движком

Общий byte/ASCII-профиль: построение буквальных и последовательных шаблонов, повторения с обеими стратегиями, уникальные именованные захваты и ссылка на ранее объявленную группу; wholeMatch/matches; ленивые неперекрывающиеся eachMatch; matchedValue/captureValue; полная замена строкой или callback; split с пустыми краевыми полями. Пустые совпадения продвигаются по правилам движка, отсутствующий и пустой capture различаются.

Это отдельное сравнение реализации. Клиенты Perl **не импортируют** этот модуль: они используют настоящий CORE/List::Util. LMX вызывает предлагаемое ядро.

## Граница реализации

Perl использует собственный regex engine для распознавания/поиска. В отдельном модуле самостоятельно реализованы строитель шаблона, validation, снимок Match, состояние итератора, выбор/сборка результата замены, однократный callback и сборка split. Модуль не вызывает одноимённые s///, native split(pattern), List::Util либо Perl-клиент. LMX ниже использует свой существующий Pattern engine; его полные примитивы, комбинаторы, TextView, курсоры и FxSeq/runtime доступны в канонической src/regex, а не скрыты в клиенте.

## Размер

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX | 8426 | 12192 | 363 |
| Perl | <span style="color:#176233"><u>3999</u></span> | 5209 | 168 |

## LMX

[Исходник](source/lmx/PI07.lmx). Корни извлекаются из канонических модулей; SHA-256 фиксируется в examples.json.

```lmx
RxTextViewMake:
    source :@[]char
    profile :int
    return: @
    make:
        @:
            validated := RxTextBuild\make(source := source, profile := profile)
            out := (merge(@TextView, ()))
        out\source := source
        out\profile := profile
        return: out

RxPrepare:
    source :@TextView
    return: @
    make:
        prepared :@ RxTextBuild\make(source := source\source, profile := source\profile)
        prepared\view := source
        return: prepared

RxByteText:
    source :@[]char
    return: @
    byteText:
        return: RxTextViewMake\make(source := source, profile := 1)

RxPrimitiveConfig:
    probe :@ 0
    payload :@ 0

RxLiteral:
    value :@
    return: @
    literal:
        return: RxPrimitiveMake\make(@(RxLiteralProbe\probe), value)

RxSameAs:
    name :[]char
    return: @
    sameAs:
        payload :@ (merge(@RxNameConfig, ()))
        sys.resize(payload\name, length(name))
        payload\name := name
        return: RxPrimitiveMake\make(@(RxSameAsProbe\probe), payload)

RxPartsConfig:
    originalParts :@ 0
    parts :[]@ []

RxPartsPrepare:
    patterns :@
    return: @
    prepare:
        throws: copy(@(FxThrows\pattern))
        info :@ FxSeqInfo\get(source := patterns)
        parts :[]@ []
        sys.resize(parts, length(patterns))
        i :int 0
        while: i < length(patterns)
            item :@ FxSeqRead\read(patterns i)
            parts[i] := RxNormalize\make(value := item)
            i += 1
        config :@ (merge(@RxPartsConfig, ()))
        config\originalParts := patterns
        sys.resize(config\parts, length(parts))
        config\parts := parts
        return: config

RxSequence:
    patterns :@
    return: @
    then:
        throws: copy(@(FxThrows\pattern))
        config :@ RxPartsPrepare\prepare(patterns := patterns)
        if: length(config\parts) = 0
            return: emptyPattern
        if: length(config\parts) = 1
            return: config\parts[0]
        return: RxPatternFactory\make(@(RxSequenceOpen\open), config)

RxRepeatConfig:
    pattern :@ 0
    minimum :int 0
    bounded :int 0
    maximum :int 0
    order :int 0

RxRepeated:
    pattern :@
    minimum :int 0
    maximum :@ unbounded
    order :int extendFirst
    return: @
    repeated:
        throws: copy(@(FxThrows\pattern))
        if: minimum < 0
            throw: PatternArgument()
        if: order != extendFirst && order != stopFirst
            throw: PatternArgument()
        config :@ (merge(@RxRepeatConfig, ()))
        config\pattern := RxNormalize\make(value := pattern)
        config\minimum := minimum
        config\order := order
        # A copied configuration keeps its role; identity is not its contract.
        if: FxKernel\acceptsRequirement(candidate := maximum, requirement := @RxUnbounded) = 0
            bound :int maximum@
            if: bound < minimum || bound < 0
                throw: PatternArgument()
            config\bounded := 1
            config\maximum := bound
        return: RxPatternFactory\make(@(RxRepeatOpen\open), config)

RxCaptureConfig:
    name :[]char ""
    pattern :@ 0

RxCapture:
    name :[]char
    pattern :@
    return: @
    capture:
        throws: copy(@(FxThrows\pattern))
        config :@ (merge(@RxCaptureConfig, ()))
        sys.resize(config\name, length(name))
        config\name := name
        config\pattern := RxNormalize\make(value := pattern)
        return: RxPatternFactory\make(@(RxCaptureOpen\open), config)

RxThenOperand:
    @: left right
    required: left right
    return: @
    then:
        throws: copy(@(FxThrows\pattern))
        return: RxSequence\then(patterns := FxTwo\make(left right))

RxRepeatOperands:
    @: left right
    required: left right
    return: @
    times:
        throws: copy(@(FxThrows\pattern))
        count :int right@
        return: RxRepeated\repeated(pattern := left, minimum := count, maximum := right)
    atLeast:
        throws: copy(@(FxThrows\pattern))
        count :int right@
        return: RxRepeated\repeated(pattern := left, minimum := count)
    atMost:
        throws: copy(@(FxThrows\pattern))
        # RxRepeated checks both endpoints, including a negative maximum.
        return: RxRepeated\repeated(pattern := left, maximum := right)

RxSelectAt:
    source :@RxPreparedSource
    pattern :@Pattern
    int:
        position
        whole := 0
        nonEmpty := 0
    return: @
    select:
        # heldWhole filters the END heldPosition only; the supplied start may be nonzero.
        @: heldSource := source, heldPattern := pattern
        int:
            heldPosition := position
            heldWhole := whole
            heldNonEmpty := nonEmpty
        @: cursor := RxOpen\open(heldPattern heldSource heldPosition 0), next := cursor()
        while: next\present != 0
            candidate :@ next\value
            accepted :int 1
            if: heldWhole != 0 && candidate\position != length(heldSource\units)
                accepted := 0
            if: heldNonEmpty != 0 && candidate\position = heldPosition
                accepted := 0
            if: accepted != 0
                return: FxSome\some(value := RxMatchMake\make(heldSource heldPosition candidate))
            next := cursor()
        return: FxNone\none()

RxWholeMatch:
    @: source pattern
    return: @
    wholeMatch:
        throws: copy(@(FxThrows\pattern))
        @:
            prepared := RxPrepareSource\make(source := source)
            ready := RxNormalize\make(value := pattern)
        return: RxSelectAt\select(source := prepared, pattern := ready, position := 0, whole := 1)

RxFindState:
    source :@ 0
    pattern :@ 0
    position :int 0
    nonEmpty :int 0
    finished :int 0

RxFindStateMake:
    source :@RxPreparedSource
    pattern :@Pattern
    return: @
    make:
        out :@ (merge(@RxFindState, ()))
        out\source := source
        out\pattern := pattern
        return: out

RxFindNext:
    state :@
    return: @
    step:
        heldState :@ state
        if: heldState\finished != 0
            return: FxNone\none()
        end :int length(heldState\source\units)
        while: heldState\position <= end
            selected :@ RxSelectAt\select(source := heldState\source, pattern := heldState\pattern, position := heldState\position, nonEmpty := heldState\nonEmpty)
            if: selected\present != 0
                matched :@ selected\value
                if: matched\end > matched\begin
                    heldState\position := matched\end
                    heldState\nonEmpty := 0
                else:
                    if: matched\end = end
                        heldState\finished := 1
                    else:
                        heldState\nonEmpty := 1
                ---
                return: selected
            heldState\nonEmpty := 0
            if: heldState\position = end
                heldState\finished := 1
                return: FxNone\none()
            heldState\position += 1
        heldState\finished := 1
        return: FxNone\none()

RxFindAllOwner:
    state :@ 0
    Next:
        return: @
        next:
            throws: Stop
            @: owner := parent(), state := owner\state
            while: 1
                selected :@ RxFindNext\step(state := state)
                if: selected\present = 0
                    throw: Stop()
                yield: selected\value

RxEachMatch:
    @: source pattern
    return: @
    eachMatch:
        throws: copy(@(FxThrows\pattern))
        @:
            prepared := RxPrepareSource\make(source := source)
            ready := RxNormalize\make(value := pattern)
        # Construct the graph before installing this search state.
        owner :@ (merge(@RxFindAllOwner, ()))
        owner := parent(parent(@(owner\Next\next)))
        owner\state := RxFindStateMake\make(prepared ready)
        return: @(owner\Next\next)

RxMatches:
    @: source pattern
    return: int
    matches:
        throws: copy(@(FxThrows\pattern))
        found :@ RxWholeMatch\wholeMatch(source := source, pattern := pattern)
        return: found\present

RxMatchedValue:
    result :@Match
    return: @
    matchedValue:
        throws: copy(@(FxThrows\pattern))
        return: RxSourceSlice\copyValue(result\prepared result\begin result\end)

RxLastCapture:
    result :@Match
    name :[]char
    return: @
    lastCapture:
        throws: copy(@(FxThrows\predicate))
        latest :@ RxCaptureLatest\find(result\captures name)
        if: latest\present = 0
            return: latest
        entry :@ latest\value
        return: FxSome\some(value := RxSpanMake\make(result\prepared entry\begin entry\end))

RxCaptureValue:
    result :@Match
    name :[]char
    return: @
    captureValue:
        throws: copy(@(FxThrows\pattern))
        latest :@ RxLastCapture\lastCapture(result name)
        if: latest\present = 0
            return: latest
        @:
            span := latest\value
            text := RxSourceSlice\copyValue(span\prepared span\begin span\end)
        return: FxSome\some(value := text)

RxReplace:
    @: source pattern
    replacement :@RxReplacementInput
    return: @
    replace:
        throws: copy(@(FxThrows\pattern))
        @:
            admittedReplacement := replacement
            prepared := RxPrepareSource\make(source := source)
            ready := RxNormalize\make(value := pattern)
            state := RxFindStateMake\make(prepared ready)
            out := RxSourceSlice\copyValue(prepared 0 0)
        copiedUntil :int 0
        selected :@ RxFindNext\step(state := state)
        while: selected\present != 0
            @:
                matched := selected\value
                replacementValue := RxReplacementValue\make(admittedReplacement matched)
            RxSourceAppendSpan\append(out prepared copiedUntil matched\begin)
            RxSourceAppend\append(out replacementValue prepared)
            copiedUntil := matched\end
            selected := RxFindNext\step(state := state)
        # Search position and source-copy position remain separate.
        RxSourceAppendSpan\append(out, prepared, copiedUntil, length(prepared\units))
        return: out

RxSplit:
    @: source pattern
    return: @
    split:
        throws: copy(@(FxThrows\pattern))
        @:
            prepared := RxPrepareSource\make(source := source)
            ready := RxNormalize\make(value := pattern)
            state := RxFindStateMake\make(prepared ready)
        parts :[]@ []
        copiedUntil :int 0
        selected :@ RxFindNext\step(state := state)
        while: selected\present != 0
            @:
                matched := selected\value
                text := RxSourceSlice\copyValue(prepared copiedUntil matched\begin)
            FxSeqPush\append(parts text)
            copiedUntil := matched\end
            selected := RxFindNext\step(state := state)
        tail :@ RxSourceSlice\copyValue(prepared, copiedUntil, length(prepared\units))
        FxSeqPush\append(parts tail)
        return: parts

RxReplacementInput:
    literal :@ 0
    operation :@ 0

RxReplacementLiteral:
    value :@
    return: @
    accept:
        throws: copy(@(FxThrows\pattern))
        FxSeqInfo\get(value)
        result :@ (merge(@RxReplacementInput, ()))
        result\literal := value
        return: result

RxReplacementCallable:
    operation :@
    return: @
    accept:
        throws: copy(@(FxThrows\pattern))
        shape :@ FxKernel\signature(operation)
        if: shape\explicitArity != 1 || shape\hasResult = 0
            throw: FxArity()
        result :@ (merge(@RxReplacementInput, ()))
        result\operation := operation
        return: result

RxReplacementValue:
    replacement :@RxReplacementInput
    matched :@Match
    return: @
    make:
        throws: copy(@(FxThrows\pattern))
        result :@ replacement\literal
        if: replacement\operation != 0
            result := FxApply\apply(replacement\operation, FxOne\make(matched))
        source :@RxPreparedSource matched\prepared
        validate :@ source\domain\literalUnits
        validate(value := result, profile := source\profile)
        return: result
```

## Perl

[Исходник](source/perl/PI07.pm).

```perl
package PerlComparison::Patterns;
use strict;
use warnings;
sub text {
    my ($source) = @_;
    defined($source) && !ref($source) or die "PatternEncoding\n";
    for my $character (CORE::split //, $source) {
        ord($character) <= 255 or die "PatternEncoding\n";
    }
    return "$source";
}
sub literal {
    return quotemeta(text($_[0]));
}
sub sequence {
    my ($parts) = @_;
    ref($parts) eq 'ARRAY' or die "PatternArgument\n";
    my $source = '';
    for my $part (@$parts) {
        defined($part) && !ref($part) or die "PatternArgument\n";
        $source .= "(?:$part)";
    }
    return $source;
}
sub name {
    my ($name) = @_;
    defined($name) && !ref($name) && $name =~ /\A[A-Za-z_][A-Za-z0-9_]*\z/
        or die "PatternArgument\n";
    return $name;
}
sub capture {
    my ($name, $pattern) = @_;
    $name = name($name);
    defined($pattern) && !ref($pattern) or die "PatternArgument\n";
    return "(?<$name>$pattern)";
}
sub same_as {
    my $name = name($_[0]);
    return "\\k<$name>";
}
sub repeated {
    my ($pattern, $minimum, $maximum, $extend_first) = @_;
    $minimum = 0 unless defined $minimum;
    $extend_first = 1 unless defined $extend_first;
    defined($pattern) && !ref($pattern) or die "PatternArgument\n";
    !ref($minimum) && $minimum =~ /\A[0-9]+\z/ or die "PatternArgument\n";
    if (defined $maximum) {
        !ref($maximum) && $maximum =~ /\A[0-9]+\z/ && $maximum >= $minimum
            or die "PatternArgument\n";
    }
    !ref($extend_first) && $extend_first =~ /\A[01]\z/
        or die "PatternArgument\n";
    return '' if $pattern eq '';
    my $bound = defined($maximum) ? "$minimum,$maximum" : "$minimum,";
    return "(?:$pattern){$bound}" . ($extend_first ? '' : '?');
}
sub then_pattern {
    @_ >= 2 or die "PatternArgument\n";
    return sequence([@_]);
}
sub times {
    my ($pattern, $count) = @_;
    defined($count) or die "PatternArgument\n";
    return repeated($pattern, $count, $count, 1);
}
sub at_least {
    my ($pattern, $minimum) = @_;
    defined($minimum) or die "PatternArgument\n";
    return repeated($pattern, $minimum, undef, 1);
}
sub at_most {
    my ($pattern, $maximum) = @_;
    defined($maximum) or die "PatternArgument\n";
    return repeated($pattern, 0, $maximum, 1);
}
sub optional {
    return repeated($_[0], 0, 1, 1);
}
sub compiled {
    my ($pattern, $whole) = @_;
    defined($pattern) && !ref($pattern) or die "PatternArgument\n";
    my $ready = $whole ? "\\A(?:$pattern)\\z" : "(?:$pattern)";
    my $regex = eval { qr/$ready/ };
    die "PatternArgument: $@" if $@;
    return $regex;
}
sub snapshot {
    my ($source) = @_;
    return {source => $source, begin => $-[0], end => $+[0], captures => {%+}};
}
sub checked_match {
    my ($match) = @_;
    ref($match) eq 'HASH' && ref($match->{captures}) eq 'HASH'
        or die "MatchType\n";
    defined($match->{source}) && !ref($match->{source}) or die "MatchType\n";
    for my $key ('begin', 'end') {
        defined($match->{$key}) && !ref($match->{$key}) && $match->{$key} =~ /\A[0-9]+\z/
            or die "PatternPosition\n";
    }
    $match->{begin} <= $match->{end} && $match->{end} <= length($match->{source})
        or die "PatternPosition\n";
    return $match;
}
sub whole_match {
    my ($source, $pattern) = @_;
    $source = text($source);
    my $regex = compiled($pattern, 1);
    return [0, undef] unless $source =~ /$regex/;
    return [1, snapshot($source)];
}
sub matches {
    return whole_match(@_)->[0];
}
sub each_match {
    my ($source, $pattern) = @_;
    $source = text($source);
    my $regex = compiled($pattern, 0);
    my $finished = 0;
    pos($source) = 0;
    return sub {
        return undef if $finished;
        if ($source =~ /$regex/gc) {
            return snapshot($source);
        }
        $finished = 1;
        return undef;
    };
}
sub matched_text {
    my $match = checked_match($_[0]);
    return substr($match->{source}, $match->{begin}, $match->{end} - $match->{begin});
}
sub capture_text {
    my ($match, $name) = @_;
    checked_match($match);
    $name = name($name);
    return [0, undef] unless exists $match->{captures}{$name};
    return [1, $match->{captures}{$name}];
}
sub replace_all {
    my ($source, $pattern, $replacement) = @_;
    $source = text($source);
    my $callback = ref($replacement) eq 'CODE';
    $replacement = text($replacement) unless $callback;
    my $next = each_match($source, $pattern);
    my ($out, $copied_until) = ('', 0);
    while (my $match = $next->()) {
        $out .= substr($source, $copied_until, $match->{begin} - $copied_until);
        my $insert = $callback ? text($replacement->($match)) : $replacement;
        $out .= $insert;
        $copied_until = $match->{end};
    }
    return $out . substr($source, $copied_until);
}
sub split_parts {
    my ($source, $pattern) = @_;
    $source = text($source);
    my $next = each_match($source, $pattern);
    my @out;
    my $copied_until = 0;
    while (my $match = $next->()) {
        push @out, substr($source, $copied_until, $match->{begin} - $copied_until);
        $copied_until = $match->{end};
    }
    push @out, substr($source, $copied_until);
    return \@out;
}
1;
```

## Проверка и ограничения

Это сравнение операций над общим согласованным regex-профилем, не порт всего Perl engine и не равенство всех возможностей LMX Pattern. В Perl имена capture ограничены ASCII-идентификаторами и уникальны, sameAs ссылается на объявленную предыдущую группу; повторная история captureValues и lookbehind здесь не заявлены. Исходный текст не меняется во время курсора. Все byte-значения 0..255 допустимы; Unicode-сопоставление не подменяется этим профилем. Ошибка callback распространяется, не превращается в отсутствие совпадения. Сами Pattern-строители раскрыты здесь отдельно; реальные клиенты Perl записаны обычным regex-синтаксисом. Для проверки допуска Pattern/replacement/max-count LMX теперь использует внутренний readonly acceptsRequirement и конечные FxKernelFailure/FxTypeToken. Это текущий native integration gate AR01, а не исполненный в архиве провайдер.

Запуск Perl: [отчёт](../validation/implementation_tests.json). LMX: **NOT_RUN**; проверка текста не подменяет запуск.

## Первичные источники

- <https://perldoc.perl.org/5.40.1/perlre>
- <https://perldoc.perl.org/5.40.1/perlop#Regexp-Quote-Like-Operators>
- <https://perldoc.perl.org/5.40.1/perlop#The-empty-pattern>
- <https://perldoc.perl.org/5.40.1/functions/pos>
- <https://perldoc.perl.org/5.40.1/functions/split>
