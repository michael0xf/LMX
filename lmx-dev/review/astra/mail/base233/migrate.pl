#!/usr/bin/env perl
# Convert a single source on stdin. Optional argument: the entry from column 3.
# With a separate entry the preparer must call AcceptanceLaunch\start instead.
use strict;
use warnings;
use FindBin;
local $/;
sub template {
    open my $h, '<', "$FindBin::Bin/$_[0].lm2.in" or die "$!\n";
    return scalar <$h>;
}
my $text = <STDIN>;
$text =~ s/\r\n/\n/g;
die "driver name occupied\n" if $text =~ /^Acceptance(?:Launch|Driver|Relay):/m;
my $driver = template('driver');
my $external = shift;
my $target = $external;
# The two executable roots in the table have no callable entry.
# Move only their top-level statements into one ordinary method.
if (!defined $external && ($text =~ /^k :int 4\nBox\\turns := Box\\turns \+ 1\n/m ||
                            $text =~ /^finally:\n    Probe\\ran := Probe\\ran \+ 1\n/m)) {
    my $tail=substr($text,$-[0]);
    $text=substr($text,0,$-[0]);
    $tail =~ s/^Give\\of\(/return: Give\\of(/m;
    $tail =~ s/^/        /mg;
    $text.="OriginalRoot:\n    return: int\n    run:\n".$tail."\nOriginalRoot\\run()\n";
}
unless (defined $external) {
    $text =~ s/^(\w+\\\w+)\(\)\s*\z//m or die "no single root call\n";
    $target = $1;
}
$target =~ /^(\w+)\\(\w+)\z/ or die "complex entry\n";
my ($module,$method)=($1,$2);
$text =~ s/^end: \Q$module\E\s*\z//m;
$text =~ s/\s*\z/\n/;
my $original = template('original');
$original =~ s/ORIGINAL/$module/g;
my $pin = $text =~ s/^        if: BookDriver\\turns = 100\n            BookDriver\\result := Probe\\run\(\)\n//m;
my $pattern = quotemeta $original;
$pattern =~ s/TARGET/(\\w+\\\\\\w+)/;
if ($method eq 'start' && $text =~ s/^$pattern\z//m) {
    $target = $1;
    if ($pin) {
        $driver =~ s/        child :/        native :int 0\n        if: native != 0\n            return: Probe\\run()\n        child :/;
    }
    # A refused method used to leave the original driver at its initial result.
    $driver =~ s/^(                        AcceptanceDriver\\receive\\put)$/$1\n                    undelivered:\n                        AcceptanceDriver\\receive\\put(126)/m;
} else {
    die "special driver\n" if $pin || $text =~ /^\Q$module\E:\n    turns :int 0\n    result :int 126/m;
    $text =~ /^\Q$module\E:\n(?:(?:    [^\n]*|#[^\n]*)?\n)*?^    return: int\n(?:    (?:#|\w+ :)[^\n]*\n)*    \Q$method\E:\n((?:(?:        [^\n]*|#[^\n]*)?\n)+)/m or die "no int entry\n";
    my ($start,$end,$body)=($-[1],$+[1],$1);
    if ($target =~ /^(?:EndturnDeep|EndturnPastCatch|RecordTurn|OriginalRoot)\\run$/) {
        # Keep the actual nonlocal exit. The pending request is published at that very boundary.
        my $count = ($text =~ s/^( +)sys\.endturn\(\)$/$1AcceptanceWake\\send()\n$1sys.endturn()/mg);
        die "unexpected nesting\n" unless $count == 1;
        $text=template('wake')."\n".$text;
    } else {
        die "nested procedure\n" if $body =~ /^ +return: (?:int|uint|long|double)\s*$/m;
        $body =~ s/^( +)sys\.endturn\(\)([ \t]*(?:#.*)?)$/$1return: AcceptanceRelay\\wait()$2/mg or die "no direct yield\n";
        die "mixed yield\n" if $body =~ /^[^#\n]*sys\.endturn/m;
        substr($text,$start,$end-$start)=$body;
    }
    $text=template('steps')."\n".$text;
    # At most one request in flight. A separate flag leaves the whole int range available.
    $driver =~ s/^(        value :int\n        put:\n)            AcceptanceDriver\\result := value\n            AcceptanceDriver\\ready := 1/        value :int\n        again :int\n        put:\n            if: again != 0\n                AcceptanceDriver\\sent := 0\n            else:\n                AcceptanceDriver\\result := value\n                AcceptanceDriver\\ready := 1/m;
    $driver =~ s/                    up\\TARGET\(\)\n                    answer:\n                        AcceptanceDriver\\receive\\put/                    up\\AcceptanceLaunch\\advance()/;
    $driver =~ s/    sent :int 0/    sent :int 1/;
    my $call = template('step-call');
    $driver =~ s/^    finish:/$call    finish:/m;
    $driver =~ s/^        post:\n            ask:\n                child/        AcceptanceLaunch\\worker := child\n        post:\n            ask:\n                child/m;
    # Connect before the first step. It can end the turn from deep in a call.
    my $warm = $text =~ /^AcceptanceWake:/m ? "        AcceptanceWake\\worker := child\n" : "";
    $driver =~ s/^        return: 0$/$warm        AcceptanceLaunch\\advance()\n        return: 0/m;
}
$driver =~ s/^AcceptanceLaunch\\start\(\)\n\z//m if defined $external;
$driver =~ s/TARGET/$target/g;
print "$text\n$driver";
