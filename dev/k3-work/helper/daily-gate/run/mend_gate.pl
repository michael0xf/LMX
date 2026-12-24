#!/usr/bin/perl
# mend_gate.pl (helper, 24 December 2026): rewrites the kernel-root paths of the form gate's CODE to the form of
# html/LMX_grammar.en.md (section field paths, the paragraph on kernel packages): a kernel package's first member takes
# one dot, later steps keep the backslash. `Platform\name\environment(...)` becomes `Platform.name\environment(...)`.
# Only the part of each line before a `#` is changed (the comments are no code); no string literal holds a `#`.
# Usage: perl mend_gate.pl < form_gate_today.lm2 > form_gate_mended.lm2
use strict;
use warnings;

while (my $line = <STDIN>) {
    my ($code, $rest) = $line =~ /^([^#]*)(.*)$/s;
    # the root is a whole word (not part of a longer name, not after a dot, a backslash or a sign @)
    $code =~ s/(?<![A-Za-z0-9_.\\@])(Platform|Memory|Printer|Records|Names|Types|Arena|Document|Reader)\\/$1 . "."/ge;
    print $code, $rest;
}
