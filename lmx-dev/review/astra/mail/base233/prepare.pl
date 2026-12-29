#!/usr/bin/env perl
# Create an overlay and a copy of the case table. Never edit inputs.
use strict;
use warnings;
use FindBin;
use File::Path qw(make_path);
use File::Basename qw(dirname);
my ($tree,$list,$cases,$out)=@ARGV;
die "usage: prepare.pl TREE ROOT-ENDTURN.tsv CASES.tsv NEW_DIRECTORY\n" unless @ARGV==4;
open my $roots,'<',$list or die "$list: $!\n";
open my $table,'<',$cases or die "$cases: $!\n";
mkdir $out or die "$out: $!\n";
open my $log,'>',"$out/report.tsv" or die $!;
open my $copy,'>',"$out/cases.tsv" or die $!;
my %wanted;
while (<$roots>) {
    my (undef,$path)=split /\t/;
    next unless defined $path && $path =~ m{^lmx-dev/kernel-3/(tests|programs)/[\w./-]+\.lm2$} && $path !~ /\.\./;
    $wanted{$path}=1;
}
my @rows=<$table>;
my %entries;
my %non_run;
sub path_for {
    my $name=shift;
    return '' if !$name;
    $name =~ s{^\.\./programs/}{programs/} or $name="tests/$name";
    return "lmx-dev/kernel-3/$name";
}
for (@rows) {
    next if /^#/;
    my (undef,$name,$entry,$expected)=split /\t/;
    my $path=path_for($name);
    $entries{$path}{$entry}=1 if $wanted{$path};
    $non_run{$path}=1 if $wanted{$path} && $expected !~ /^-?\d+$/;
}
my %changed;
for my $path (sort keys %wanted) {
    my @keys=keys %{$entries{$path} // {}};
    if ($non_run{$path}) {
        print $log "$path\tunchanged\trefusal or special verdict\n";
        next;
    }
    if (-f "$tree/$path") {
        open my $src,"<","$tree/$path" or die $!;
        my $body=do {local $/; <$src>};
        if ($body !~ /^ +sys\.endturn\(\)/m) {
            print $log "$path\tunchanged\tno standalone yield\n";
            next;
        }
        @keys=("-") if !@keys && $body =~ /^BookDriver\\start\(\)\s*\z/m;
    }
    if (@keys!=1 || !-f "$tree/$path") {
        print $log "$path\tmanual\tmissing or multiple entries\n";
        next;
    }
    my $entry=$keys[0];
    my $dst="$out/$path";
    make_path(dirname($dst));
    my $pid=fork();
    die "fork: $!" unless defined $pid;
    if (!$pid) {
        open STDIN,'<',"$tree/$path" or die $!;
        open STDOUT,'>',$dst or die $!;
        open STDERR,'>',"$out/reason" or die $!;
        exec $^X,"$FindBin::Bin/migrate.pl",($entry eq '-' ? () : ($entry)) or die $!;
    }
    waitpid($pid,0);
    if ($?) {
        unlink $dst;
        open my $err,'<',"$out/reason" or die $!;
        my $why=<$err> // "unknown error\n";
        print $log "$path\tmanual\t$why";
        next;
    }
    $changed{$path}=1;
    print $log "$path\tconverted\t$entry\n";
}
unlink "$out/reason" if -f "$out/reason";
for (@rows) {
    if (!/^#/) {
        my @r=split /\t/,$_,4;
        if ($changed{path_for($r[1])} && $r[2] ne '-') {
            $r[2]='AcceptanceLaunch\start';
            $_=join "\t",@r;
        }
    }
    print $copy $_ or die $!;
}
close $copy or die $!;
print scalar(keys %changed)," / ",scalar(keys %wanted)," converted\n";
