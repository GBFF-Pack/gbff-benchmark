package bench;

import java.io.BufferedWriter;
import java.io.File;
import java.io.IOException;
import java.lang.management.ManagementFactory;
import java.lang.management.MemoryPoolMXBean;
import java.lang.management.MemoryType;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

import org.biojava.nbio.core.sequence.DNASequence;
import org.biojava.nbio.core.sequence.compound.NucleotideCompound;
import org.biojava.nbio.core.sequence.features.FeatureInterface;
import org.biojava.nbio.core.sequence.features.Qualifier;
import org.biojava.nbio.core.sequence.io.GenbankReaderHelper;
import org.biojava.nbio.core.sequence.location.template.AbstractLocation;
import org.biojava.nbio.core.sequence.template.AbstractSequence;

/**
 * Benchmark harness: BioJava (biojava-core, GenbankReaderHelper).
 *
 * Same CLI, tasks, timing loop and stdout JSON schema as the Python and Perl
 * harnesses:
 *
 *   java -jar target/bench-biojava.jar --input FILE --task {extract,parse,json}
 *        [--runs 30] [--min-runs 3] [--warmup 3] [--max-seconds 120] [--outdir DIR]
 *
 * JVM notes for the thesis: the JIT compiles hot code during the first
 * iterations, so warm-up matters more here than for the other tools; the
 * first (cold) call is reported separately as first_call_sec. GC and JIT run
 * on extra threads, so CPU utilisation can exceed 100 %. Heap size is set by
 * the orchestrator (-Xmx); peak RSS of a JVM partly reflects heap sizing
 * policy, so jvm_peak_heap_used_bytes is reported as well.
 */
public final class BenchBioJava {

    private static final long T0 = System.nanoTime();

    private BenchBioJava() { }

    private static final class Args {
        String input, task, outdir = "_out_biojava";
        int runs = 30, minRuns = 3, warmup = 3;
        double maxSeconds = 120.0;
    }

    private static Args parseArgs(String[] a) {
        Args r = new Args();
        for (int i = 0; i < a.length; i++) {
            String k = a[i];
            String v = i + 1 < a.length ? a[i + 1] : null;
            switch (k) {
                case "--input": r.input = v; i++; break;
                case "--task": r.task = v; i++; break;
                case "--outdir": r.outdir = v; i++; break;
                case "--runs": r.runs = Integer.parseInt(v); i++; break;
                case "--min-runs": r.minRuns = Integer.parseInt(v); i++; break;
                case "--warmup": r.warmup = Integer.parseInt(v); i++; break;
                case "--max-seconds": r.maxSeconds = Double.parseDouble(v); i++; break;
                default: throw new IllegalArgumentException("unknown argument " + k);
            }
        }
        if (r.input == null || r.task == null || !r.task.matches("extract|parse|json")) {
            throw new IllegalArgumentException("need --input FILE --task {extract,parse,json}");
        }
        r.warmup = Math.max(r.warmup, 1);
        return r;
    }

    // ------------------------------------------------------------------ parse
    private static DNASequence load(String path) throws Exception {
        LinkedHashMap<String, DNASequence> m = GenbankReaderHelper.readGenbankDNASequence(new File(path));
        return m.values().iterator().next();
    }

    private static String qual(FeatureInterface<?, ?> f, String[] keys, String dflt) {
        Map<String, List<Qualifier>> q = f.getQualifiers();
        for (String k : keys) {
            List<Qualifier> l = q.get(k);
            if (l != null && !l.isEmpty() && l.get(0).getValue() != null && !l.get(0).getValue().isEmpty()) {
                return l.get(0).getValue();
            }
        }
        return dflt;
    }

    private static String featureSeq(AbstractLocation loc, DNASequence seq) {
        // getRelevantSubSequence concatenates the resolved sub-locations of a
        // join/order; simple locations use getSubSequence. Both are
        // strand-aware (reverse complement on the minus strand).
        if (loc.isComplex()) {
            return loc.getRelevantSubSequence(seq).getSequenceAsString();
        }
        return loc.getSubSequence(seq).getSequenceAsString();
    }

    private static void writeFasta(Path p, List<String[]> entries) throws IOException {
        try (BufferedWriter w = Files.newBufferedWriter(p, StandardCharsets.UTF_8)) {
            for (String[] e : entries) {
                w.write('>');
                w.write(e[0]);
                w.write('\n');
                String s = e[1];
                for (int i = 0; i < s.length(); i += 70) {
                    w.write(s, i, Math.min(70, s.length() - i));
                    w.write('\n');
                }
            }
        }
    }

    // ---------------------------------------------------------------- extract
    private static Map<String, Integer> extract(String path, Path outdir) throws Exception {
        DNASequence seq = load(path);
        String rid = seq.getAccession() != null ? seq.getAccession().toString() : "record";
        List<String[]> cds = new ArrayList<>(), genes = new ArrayList<>(), rnas = new ArrayList<>();
        int skipped = 0;
        for (FeatureInterface<AbstractSequence<NucleotideCompound>, NucleotideCompound> f : seq.getFeatures()) {
            String key = f.getType();
            if ("CDS".equals(key)) {
                String tr = qual(f, new String[] {"translation"}, null);
                if (tr != null) {
                    cds.add(new String[] {rid + "|CDS|" + qual(f, new String[] {"protein_id", "locus_tag", "gene"}, "NA"),
                                          tr.replaceAll("\\s+", "")});
                }
            } else if ("gene".equals(key) || key.contains("RNA")) {
                String s;
                try {
                    s = featureSeq(f.getLocations(), seq);
                } catch (RuntimeException ex) { // remote / unsupported location
                    skipped++;
                    continue;
                }
                if ("gene".equals(key)) {
                    genes.add(new String[] {rid + "|gene|" + qual(f, new String[] {"gene", "locus_tag"}, "NA"), s});
                } else {
                    rnas.add(new String[] {rid + "|" + key + "|" + qual(f, new String[] {"product", "locus_tag", "gene"}, "NA"), s});
                }
            }
        }
        writeFasta(outdir.resolve("proteins.faa"), cds);
        writeFasta(outdir.resolve("genes.fna"), genes);
        writeFasta(outdir.resolve("rna.fna"), rnas);
        Map<String, Integer> c = new LinkedHashMap<>();
        c.put("CDS", cds.size());
        c.put("gene", genes.size());
        c.put("RNA", rnas.size());
        c.put("skipped", skipped);
        return c;
    }

    // ------------------------------------------------------------------- json
    private static void jstr(StringBuilder b, String s) {
        if (s == null) { b.append("null"); return; }
        b.append('"');
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            switch (ch) {
                case '"': b.append("\\\""); break;
                case '\\': b.append("\\\\"); break;
                case '\n': b.append("\\n"); break;
                case '\r': b.append("\\r"); break;
                case '\t': b.append("\\t"); break;
                default:
                    if (ch < 0x20) b.append(String.format("\\u%04x", (int) ch));
                    else b.append(ch);
            }
        }
        b.append('"');
    }

    private static long toJson(String path, Path outdir) throws Exception {
        DNASequence seq = load(path);
        StringBuilder b = new StringBuilder(seq.getLength() * 2 + 1024);
        b.append("{\"accession\":");
        jstr(b, seq.getAccession() != null ? seq.getAccession().toString() : null);
        b.append(",\"description\":");
        jstr(b, seq.getDescription());
        b.append(",\"features\":[");
        boolean firstF = true;
        for (FeatureInterface<AbstractSequence<NucleotideCompound>, NucleotideCompound> f : seq.getFeatures()) {
            if (!firstF) b.append(',');
            firstF = false;
            b.append("{\"key\":");
            jstr(b, f.getType());
            b.append(",\"location\":");
            jstr(b, String.valueOf(f.getLocations()));
            b.append(",\"qualifiers\":{");
            boolean firstQ = true;
            for (Map.Entry<String, List<Qualifier>> e : f.getQualifiers().entrySet()) {
                if (!firstQ) b.append(',');
                firstQ = false;
                jstr(b, e.getKey());
                b.append(":[");
                for (int i = 0; i < e.getValue().size(); i++) {
                    if (i > 0) b.append(',');
                    jstr(b, e.getValue().get(i).getValue());
                }
                b.append(']');
            }
            b.append("}}");
        }
        b.append("],\"sequence\":");
        jstr(b, seq.getSequenceAsString());
        b.append('}');
        Path out = outdir.resolve("record.json");
        Files.writeString(out, b, StandardCharsets.UTF_8);
        return Files.size(out);
    }

    // ---------------------------------------------------------------- metrics
    private static Long rssNow() {
        try {
            String[] f = Files.readString(Paths.get("/proc/self/statm")).trim().split("\\s+");
            return Long.parseLong(f[1]) * 4096L;
        } catch (Exception e) {
            return null;
        }
    }

    private static Long rssPeak() {
        try {
            for (String l : Files.readAllLines(Paths.get("/proc/self/status"))) {
                if (l.startsWith("VmHWM:")) {
                    return Long.parseLong(l.replaceAll("\\D+", "")) * 1024L;
                }
            }
        } catch (Exception e) { /* not Linux */ }
        return null;
    }

    private static long peakHeapUsed() {
        long s = 0;
        for (MemoryPoolMXBean p : ManagementFactory.getMemoryPoolMXBeans()) {
            if (p.getType() == MemoryType.HEAP && p.getPeakUsage() != null) s += p.getPeakUsage().getUsed();
        }
        return s;
    }

    private static long processCpuNanos() {
        java.lang.management.OperatingSystemMXBean os = ManagementFactory.getOperatingSystemMXBean();
        if (os instanceof com.sun.management.OperatingSystemMXBean) {
            return ((com.sun.management.OperatingSystemMXBean) os).getProcessCpuTime();
        }
        return -1;
    }

    private static String num(Object o) { return o == null ? "null" : o.toString(); }

    // ------------------------------------------------------------------- main
    @FunctionalInterface
    private interface Task { Object run() throws Exception; }

    public static void main(String[] argv) throws Exception {
        Args a = parseArgs(argv);
        double importSec = (System.nanoTime() - T0) / 1e9;
        Path outdir = Paths.get(a.outdir);
        Files.createDirectories(outdir);
        final String in = a.input;
        Task one;
        switch (a.task) {
            case "parse": one = () -> load(in); break;
            case "extract": one = () -> extract(in, outdir); break;
            default: one = () -> toJson(in, outdir);
        }
        Long rssReady = rssNow();

        double firstCall = 0;
        String info = "";
        for (int i = 0; i < a.warmup; i++) {
            long t0 = System.nanoTime();
            Object res = one.run();
            double dt = (System.nanoTime() - t0) / 1e9;
            if (i == 0) {
                firstCall = dt;
                if (res instanceof DNASequence) {
                    DNASequence s = (DNASequence) res;
                    info = ",\"n_features\":" + s.getFeatures().size() + ",\"seq_len\":" + s.getLength();
                } else if (res instanceof Map) {
                    StringBuilder b = new StringBuilder(",\"feature_counts\":{");
                    boolean first = true;
                    for (Map.Entry<?, ?> e : ((Map<?, ?>) res).entrySet()) {
                        if (!first) b.append(',');
                        first = false;
                        b.append('"').append(e.getKey()).append("\":").append(e.getValue());
                    }
                    info = b.append('}').toString();
                } else {
                    info = ",\"json_bytes\":" + res;
                }
            }
            res = null;
            System.gc();
        }

        List<Double> times = new ArrayList<>();
        long cpu0 = processCpuNanos();
        long loop0 = System.nanoTime();
        while (times.size() < a.runs) {
            long t0 = System.nanoTime();
            Object res = one.run();
            times.add((System.nanoTime() - t0) / 1e9);
            res = null;
            System.gc(); // outside the timed region, same as gc.collect() in Python
            if (times.size() >= a.minRuns && (System.nanoTime() - loop0) / 1e9 > a.maxSeconds) break;
        }
        long cpu1 = processCpuNanos();

        String version = BenchBioJava.class.getPackage().getImplementationVersion();
        try (java.util.jar.JarFile jf = new java.util.jar.JarFile(
                new File(BenchBioJava.class.getProtectionDomain().getCodeSource().getLocation().toURI()))) {
            String v = jf.getManifest().getMainAttributes().getValue("BioJava-Version");
            if (v != null) version = v;
        } catch (Exception e) { /* running from classes dir */ }

        StringBuilder o = new StringBuilder("{");
        o.append("\"tool\":\"biojava\",\"tool_version\":");
        jstr(o, version == null ? "unknown" : version);
        o.append(",\"language\":\"java\",\"runtime\":");
        jstr(o, "Java " + System.getProperty("java.version") + " (" + System.getProperty("java.vm.name") + ")");
        o.append(",\"task\":");
        jstr(o, a.task);
        o.append(",\"input_file\":");
        jstr(o, in);
        o.append(",\"size_bytes\":").append(new File(in).length());
        o.append(",\"warmup\":").append(a.warmup);
        o.append(",\"runs\":").append(times.size());
        o.append(",\"import_sec\":").append(importSec);
        o.append(",\"first_call_sec\":").append(firstCall);
        o.append(",\"times_sec\":[");
        for (int i = 0; i < times.size(); i++) {
            if (i > 0) o.append(',');
            o.append(times.get(i));
        }
        o.append("],\"cpu_user_sec\":").append(cpu0 >= 0 ? (cpu1 - cpu0) / 1e9 : "null");
        o.append(",\"cpu_sys_sec\":0,\"cpu_split_available\":false");
        o.append(",\"rss_ready_bytes\":").append(num(rssReady));
        o.append(",\"peak_rss_self_bytes\":").append(num(rssPeak()));
        o.append(",\"jvm_peak_heap_used_bytes\":").append(peakHeapUsed());
        o.append(",\"jvm_max_heap_bytes\":").append(Runtime.getRuntime().maxMemory());
        o.append(",\"outdir\":");
        jstr(o, a.outdir);
        o.append(info).append('}');
        System.out.println(o);
    }
}
