#!/usr/bin/env perl
# Benchmark harness: BioPerl (Bio::SeqIO 'genbank', pure Perl).
#
# Same CLI, same three tasks, same timing loop and same JSON on stdout as
# tools/python/bench_common.py, so the orchestrator treats every tool alike.
#
#   perl bench_bioperl.pl --input FILE --task {extract,parse,json} \
#       [--runs 30] [--min-runs 3] [--warmup 3] [--max-seconds 120] [--outdir DIR]
#
# Requires: BioPerl (Bio::SeqIO), Time::HiRes and JSON::PP (core).
# JSON::XS is used for the json task when installed (much faster than
# JSON::PP) -- which one was used is reported in the output.
use strict;
use warnings;
use Time::HiRes qw(time);
my $T0 = time();
use Getopt::Long;
use File::Path qw(make_path);
use JSON::PP;
use Bio::SeqIO;
use Bio::Root::Version;

my $JSON_ENGINE = eval { require JSON::XS; 1 } ? "JSON::XS" : "JSON::PP";

my ($input, $task, $outdir);
my ($runs, $min_runs, $warmup, $max_seconds) = (30, 3, 3, 120);
GetOptions(
    "input=s" => \$input, "task=s" => \$task, "runs=i" => \$runs,
    "min-runs=i" => \$min_runs, "warmup=i" => \$warmup,
    "max-seconds=f" => \$max_seconds, "outdir=s" => \$outdir,
) or die "bad arguments\n";
die "--input is required\n" unless $input && -f $input;
die "--task must be extract|parse|json\n" unless $task && $task =~ /^(extract|parse|json)$/;
$outdir //= "_out_bioperl";
make_path($outdir) unless -d $outdir;
$warmup = 1 if $warmup < 1;
my $import_sec = time() - $T0;

sub rss_now {
    open(my $fh, "<", "/proc/self/statm") or return undef;
    my @f = split ' ', <$fh>; close $fh;
    return $f[1] * 4096;
}
sub rss_peak {
    open(my $fh, "<", "/proc/self/status") or return undef;
    while (<$fh>) { return $1 * 1024 if /^VmHWM:\s*(\d+)\s*kB/ }
    return undef;
}
sub qual {
    my ($f, $keys, $default) = @_;
    for my $k (@$keys) {
        next unless $f->has_tag($k);
        my ($v) = $f->get_tag_values($k);
        return $v if defined $v && length $v;
    }
    return $default;
}
sub wrap70 { my $s = shift; $s =~ s/(.{70})/$1\n/g; $s =~ s/\n$//; return $s }
sub write_fasta {
    my ($path, $entries) = @_;
    open(my $fh, ">", $path) or die "cannot write $path: $!";
    print $fh ">$_->[0]\n", wrap70($_->[1]), "\n" for @$entries;
    close $fh;
}
sub load_record {
    my $in = Bio::SeqIO->new(-file => $input, -format => "genbank");
    return $in->next_seq;
}

sub do_parse { return load_record() }

sub do_extract {
    my $seq = load_record();
    my $rid = $seq->accession_number . ($seq->seq_version ? "." . $seq->seq_version : "");
    my (@cds, @genes, @rnas);
    my $skipped = 0;
    for my $f ($seq->get_SeqFeatures) {
        my $key = $f->primary_tag;
        if ($key eq "CDS") {
            my $tr = qual($f, ["translation"], undef);
            push @cds, ["$rid|CDS|" . qual($f, [qw(protein_id locus_tag gene)], "NA"), $tr] if $tr;
        } elsif ($key eq "gene" || index($key, "RNA") >= 0) {
            # remote locations (other records) make spliced_seq fail/warn: skip
            if (grep { $_->is_remote } $f->location->each_Location) { $skipped++; next }
            my $s = eval { local $SIG{__WARN__} = sub {}; $f->spliced_seq->seq };
            if (!defined $s) { $skipped++; next }
            if ($key eq "gene") {
                push @genes, ["$rid|gene|" . qual($f, [qw(gene locus_tag)], "NA"), $s];
            } else {
                push @rnas, ["$rid|$key|" . qual($f, [qw(product locus_tag gene)], "NA"), $s];
            }
        }
    }
    write_fasta("$outdir/proteins.faa", \@cds);
    write_fasta("$outdir/genes.fna", \@genes);
    write_fasta("$outdir/rna.fna", \@rnas);
    return { CDS => scalar @cds, gene => scalar @genes, RNA => scalar @rnas, skipped => $skipped };
}

sub do_json {
    my $seq = load_record();
    my @feats;
    for my $f ($seq->get_SeqFeatures) {
        my %q;
        $q{$_} = [ $f->get_tag_values($_) ] for $f->get_all_tags;
        push @feats, { key => $f->primary_tag, location => $f->location->to_FTstring, qualifiers => \%q };
    }
    my $doc = {
        id => $seq->display_id, accession => $seq->accession_number, version => $seq->seq_version,
        description => $seq->desc, molecule => $seq->molecule, division => $seq->division,
        species => ($seq->species ? $seq->species->binomial : undef),
        features => \@feats, sequence => $seq->seq,
    };
    my $path = "$outdir/record.json";
    open(my $fh, ">", $path) or die "cannot write $path: $!";
    print $fh ($JSON_ENGINE eq "JSON::XS" ? JSON::XS->new->canonical(0)->encode($doc) : JSON::PP->new->encode($doc));
    close $fh;
    return -s $path;
}

my %fn = (parse => \&do_parse, extract => \&do_extract, json => \&do_json);
my $one = $fn{$task};
my $rss_ready = rss_now();

my ($first_call, %info);
for my $i (1 .. $warmup) {
    my $t0 = time();
    my $res = $one->();
    my $dt = time() - $t0;
    if ($i == 1) {
        $first_call = $dt;
        if ($task eq "parse") {
            my @f = $res->get_SeqFeatures;
            %info = (n_features => scalar @f, seq_len => $res->length);
        } elsif ($task eq "extract") {
            %info = (feature_counts => $res);
        } else {
            %info = (json_bytes => $res);
        }
    }
    undef $res;
}

my @times;
my @c0 = times();
my $loop_t0 = time();
while (@times < $runs) {
    my $t0 = time();
    my $res = $one->();
    push @times, time() - $t0;
    undef $res;
    last if @times >= $min_runs && time() - $loop_t0 > $max_seconds;
}
my @c1 = times();

my %out = (
    tool => "bioperl", tool_version => "$Bio::Root::Version::VERSION",
    language => "perl", runtime => sprintf("perl %vd", $^V), task => $task,
    input_file => $input, size_bytes => -s $input, warmup => $warmup,
    runs => scalar @times, import_sec => $import_sec, first_call_sec => $first_call,
    times_sec => \@times, cpu_user_sec => $c1[0] - $c0[0], cpu_sys_sec => $c1[1] - $c0[1],
    rss_ready_bytes => $rss_ready, peak_rss_self_bytes => rss_peak(),
    outdir => $outdir, json_engine => $JSON_ENGINE, %info,
);
print JSON::PP->new->canonical(1)->encode(\%out), "\n";
