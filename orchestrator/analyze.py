#!/usr/bin/env python3
"""Turn a results directory (raw/*.json from run_benchmarks.py) into tables and figures.

    python orchestrator/analyze.py results/20261204_180000 [--baseline biopython]

Writes into that directory:
    runs.csv            one row per (tool, task, file), all rounds pooled
    speedup.csv         per (tool, task, file): median speed-up vs baseline + 95 % bootstrap CI
    speedup_groups.csv  geometric-mean speed-up per (tool, task, group) and overall
    scaling.csv         per (tool, task): log-log slope of time vs file size, R^2
    summary.md          the above as Markdown tables (for the thesis appendix)
    fig_*.png           figures (needs matplotlib; skipped otherwise)

Only the standard library is required for the tables.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import random
import statistics as st
from collections import defaultdict
from pathlib import Path

# Fixed tool -> colour/marker mapping (colour follows the entity, never its rank).
TOOL_ORDER = ["gbff_toolbox", "biopython", "biotite", "gb_io", "bioperl", "biojava"]
TOOL_COLOR = {"gbff_toolbox": "#257de0", "biopython": "#f47230", "biotite": "#00b894",
              "gb_io": "#f2a600", "bioperl": "#ee7fac", "biojava": "#008a17"}
TOOL_MARKER = {"gbff_toolbox": "o", "biopython": "s", "biotite": "^", "gb_io": "D", "bioperl": "v", "biojava": "P"}
GROUP_ORDER = ["viruses", "bacteria", "fungi", "plants", "animals", "custom"]
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"
RNG = random.Random(12345)
CHECK_RANK = {"MATCH": 0, "VALID_JSON": 0, "NO_REFERENCE": 1, "DIFFERS": 2, "INVALID_JSON": 2, "FAILED": 3, "TIMEOUT": 3}


def pct(xs: list[float], p: float) -> float:
    xs = sorted(xs)
    k = (len(xs) - 1) * p
    lo, hi = math.floor(k), math.ceil(k)
    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)


def boot_median_ci(xs, n=2000):
    if len(xs) < 3:
        return (float("nan"), float("nan"))
    meds = sorted(st.median(RNG.choices(xs, k=len(xs))) for _ in range(n))
    return meds[int(0.025 * n)], meds[int(0.975 * n) - 1]


def boot_ratio_ci(base, tool, n=2000):
    if len(base) < 3 or len(tool) < 3:
        return (float("nan"), float("nan"))
    rs = sorted(st.median(RNG.choices(base, k=len(base))) / st.median(RNG.choices(tool, k=len(tool)))
                for _ in range(n))
    return rs[int(0.025 * n)], rs[int(0.975 * n) - 1]


def gmean(xs):
    xs = [x for x in xs if x and x > 0 and not math.isnan(x)]
    return math.exp(sum(map(math.log, xs)) / len(xs)) if xs else float("nan")


def loglog_fit(xs, ys):
    """log10(y) = k*log10(x) + c by least squares -> (k, c, R^2)."""
    pts = [(math.log10(x), math.log10(y)) for x, y in zip(xs, ys) if x > 0 and y > 0]
    if len(pts) < 3:
        return float("nan"), float("nan"), float("nan")
    mx = st.fmean(p[0] for p in pts)
    my = st.fmean(p[1] for p in pts)
    sxx = sum((p[0] - mx) ** 2 for p in pts)
    if sxx == 0:
        return float("nan"), float("nan"), float("nan")
    k = sum((p[0] - mx) * (p[1] - my) for p in pts) / sxx
    c = my - k * mx
    ss_tot = sum((p[1] - my) ** 2 for p in pts)
    ss_res = sum((p[1] - (k * p[0] + c)) ** 2 for p in pts)
    return k, c, (1 - ss_res / ss_tot) if ss_tot else float("nan")


def fmt(x, d=2):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "–"
    return f"{x:,.{d}f}"


def fmt_time(s):
    if s is None or (isinstance(s, float) and math.isnan(s)):
        return "–"
    return f"{s * 1e3:,.2f} ms" if s < 1 else f"{s:,.2f} s"


# --------------------------------------------------------------------------
def load(resdir: Path) -> dict[tuple, dict]:
    """Pool rounds: key (tool, task, accession) -> aggregated record."""
    agg: dict[tuple, dict] = {}
    for p in sorted((resdir / "raw").glob("*.json")):
        r = json.loads(p.read_text())
        key = (r["tool"], r["task"], r["accession"])
        a = agg.setdefault(key, {
            "tool": r["tool"], "task": r["task"], "accession": r["accession"], "set": r["set"],
            "group": r["group"], "tier": r.get("tier", ""), "organism": r.get("organism", ""),
            "size_bytes": r.get("size_bytes"), "tool_version": r.get("tool_version", ""),
            "n_features": r.get("n_features") or r.get("manifest_n_features") or "",
            "times": [], "first_call": [], "import": [], "peak_rss": [], "rss_ready": [],
            "cpu": 0.0, "loop": 0.0, "checks": [], "notes": [], "rounds": 0, "jvm_heap": [],
        })
        a["rounds"] += 1
        a["checks"].append(r.get("check", "FAILED"))
        if r.get("check_note"):
            a["notes"].append(r["check_note"])
        if "times_sec" not in r:
            a["notes"].append((r.get("stderr_tail") or "").strip().splitlines()[-1:] and
                              r["stderr_tail"].strip().splitlines()[-1][:200] or "no output")
            continue
        a["size_bytes"] = r["size_bytes"]
        a["tool_version"] = r.get("tool_version", "")
        if r.get("n_features"):
            a["n_features"] = r["n_features"]
        a["times"] += r["times_sec"]
        a["first_call"].append(r.get("first_call_sec"))
        a["import"].append(r.get("import_sec"))
        # prefer the tool's own VmHWM: on Linux the wait4 ru_maxrss of a child
        # is floored at the parent's RSS (ru_maxrss survives exec)
        a["peak_rss"].append(r.get("peak_rss_self_bytes") or r.get("proc_peak_rss_bytes"))
        if r.get("rss_ready_bytes"):
            a["rss_ready"].append(r["rss_ready_bytes"])
        if r.get("jvm_peak_heap_used_bytes"):
            a["jvm_heap"].append(r["jvm_peak_heap_used_bytes"])
        a["cpu"] += (r.get("cpu_user_sec") or 0) + (r.get("cpu_sys_sec") or 0)
        a["loop"] += sum(r["times_sec"])
        if r.get("feature_counts"):
            a["feature_counts"] = r["feature_counts"]
    return agg


def stats_row(a: dict) -> dict:
    t = a["times"]
    worst = max(a["checks"], key=lambda c: CHECK_RANK.get(c, 3))
    row = {k: a[k] for k in ("tool", "tool_version", "task", "set", "group", "tier", "accession", "organism")}
    row.update(size_bytes=a["size_bytes"], n_features=a["n_features"], rounds=a["rounds"], check=worst,
               check_note=" | ".join(sorted(set(a["notes"])))[:400])
    if not t:
        return row
    med = st.median(t)
    lo, hi = boot_median_ci(t)
    peak = max(x for x in a["peak_rss"] if x) if any(a["peak_rss"]) else None
    ready = st.median(a["rss_ready"]) if a["rss_ready"] else None
    size_mb = a["size_bytes"] / 1e6
    nf = int(a["n_features"]) if str(a["n_features"]).isdigit() else None
    row.update(
        n=len(t), median_s=med, median_ci_lo=lo, median_ci_hi=hi, mean_s=st.fmean(t),
        sd_s=st.pstdev(t), cv_pct=100 * st.pstdev(t) / st.fmean(t) if st.fmean(t) else float("nan"),
        min_s=min(t), p95_s=pct(t, 0.95), max_s=max(t),
        iqr_s=pct(t, 0.75) - pct(t, 0.25),
        first_call_s=st.median([x for x in a["first_call"] if x is not None]),
        import_s=st.median([x for x in a["import"] if x is not None]),
        throughput_MBps=size_mb / med if med else float("nan"),
        us_per_feature=(med / nf * 1e6) if nf else float("nan"),
        peak_rss_MiB=peak / 2**20 if peak else float("nan"),
        rss_ready_MiB=ready / 2**20 if ready else float("nan"),
        working_mem_MiB=(peak - ready) / 2**20 if peak and ready else float("nan"),
        mem_per_input_MB=((peak - ready) / 2**20) / size_mb if peak and ready and size_mb else float("nan"),
        jvm_peak_heap_MiB=max(a["jvm_heap"]) / 2**20 if a["jvm_heap"] else float("nan"),
        cpu_util_pct=100 * a["cpu"] / a["loop"] if a["loop"] else float("nan"),
    )
    fc = a.get("feature_counts")
    if fc:
        row.update(out_CDS=fc.get("CDS"), out_gene=fc.get("gene"), out_RNA=fc.get("RNA"), out_skipped=fc.get("skipped"))
    return row


def write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        return
    cols = []
    for r in rows:
        for k in r:
            if k not in cols:
                cols.append(k)
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


def sort_key(r):
    return (r["task"], r["set"], GROUP_ORDER.index(r["group"]) if r["group"] in GROUP_ORDER else 99,
            r.get("size_bytes") or 0, r["accession"],
            TOOL_ORDER.index(r["tool"]) if r["tool"] in TOOL_ORDER else 99)


# --------------------------------------------------------------------------
def figures(resdir, rows, speed, groups_rows, baseline):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed -- figures skipped")
        return []
    plt.rcParams.update({
        "font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": TEXT2, "xtick.color": TEXT2,
        "ytick.color": TEXT2, "axes.titlecolor": TEXT, "axes.grid": True, "grid.color": GRID,
        "grid.linewidth": 0.8, "axes.spines.top": False, "axes.spines.right": False,
        "legend.frameon": False, "axes.axisbelow": True, "savefig.dpi": 200, "savefig.bbox": "tight",
    })
    made = []
    tasks = sorted({r["task"] for r in rows})
    tools = [t for t in TOOL_ORDER if any(r["tool"] == t for r in rows)]

    # 1. time vs size (log-log), one panel per task, light set
    for task in tasks:
        sel = [r for r in rows if r["task"] == task and r.get("median_s") and r["set"] == "light"]
        if len({r["accession"] for r in sel}) < 2:
            continue
        fig, ax = plt.subplots(figsize=(7, 4.6))
        for t in tools:
            pts = sorted((r["size_bytes"] / 1e6, r["median_s"]) for r in sel if r["tool"] == t)
            if pts:
                ax.plot(*zip(*pts), color=TOOL_COLOR[t], marker=TOOL_MARKER[t], markersize=6,
                        linewidth=2, label=t, markeredgecolor="white", markeredgewidth=1)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlabel("GBFF file size (MB, log scale)")
        ax.set_ylabel("median time per iteration (s, log scale)")
        ax.set_title(f"Time vs. file size — task: {task}", loc="left")
        ax.legend(ncol=3, loc="upper left")
        p = resdir / f"fig_time_vs_size_{task}.png"
        fig.savefig(p)
        plt.close(fig)
        made.append(p)

    # 2. speed-up vs baseline by group (geometric mean), one panel per task
    for task in tasks:
        sel = [g for g in groups_rows if g["task"] == task and g["group"] != "ALL" and g["tool"] != baseline]
        if not sel:
            continue
        grps = [g for g in GROUP_ORDER if any(s["group"] == g for s in sel)]
        tls = [t for t in tools if t != baseline and any(s["tool"] == t for s in sel)]
        # Dot plot (not bars): a log-scaled ratio has no zero baseline for a bar to start from.
        from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator
        fig, ax = plt.subplots(figsize=(max(6, 1.3 * len(grps) + 2.5), 4.6))
        w = 0.7 / max(len(tls), 1)
        allv = []
        for i, t in enumerate(tls):
            xs, ys = [], []
            for j, g in enumerate(grps):
                v = next((s["geomean_speedup"] for s in sel if s["tool"] == t and s["group"] == g), None)
                if v and not math.isnan(v):
                    xs.append(j + (i - (len(tls) - 1) / 2) * w)
                    ys.append(v)
            allv += ys
            ax.vlines(xs, 1, ys, color=TOOL_COLOR[t], linewidth=2)
            ax.scatter(xs, ys, s=64, color=TOOL_COLOR[t], marker=TOOL_MARKER[t], label=t,
                       edgecolors="white", linewidths=1.5, zorder=3)
        ax.axhline(1, color=TEXT2, linewidth=1, linestyle="--")
        ax.set_yscale("log")
        lo, hi = min(allv + [1]) / 1.4, max(allv + [1]) * 1.4
        ax.set_ylim(lo, hi)
        ticks = [x for x in (0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50, 100) if lo <= x <= hi]
        ax.yaxis.set_major_locator(FixedLocator(ticks))
        ax.yaxis.set_minor_locator(NullLocator())
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}×"))
        ax.set_xticks(range(len(grps)))
        ax.set_xticklabels(grps)
        ax.set_xlim(-0.6, len(grps) - 0.4)
        ax.set_ylabel(f"speed-up vs {baseline} (geometric mean, log scale)")
        ax.set_title(f"Speed-up by organism group — task: {task}   (dashed line: {baseline} = 1×)", loc="left")
        ax.legend(ncol=len(tls), loc="upper center", bbox_to_anchor=(0.5, -0.12))
        ax.grid(axis="x", visible=False)
        p = resdir / f"fig_speedup_groups_{task}.png"
        fig.savefig(p)
        plt.close(fig)
        made.append(p)

    # 3. working memory vs size
    for task in tasks:
        sel = [r for r in rows if r["task"] == task and not math.isnan(r.get("working_mem_MiB", float("nan")))]
        if len({r["accession"] for r in sel}) < 2:
            continue
        fig, ax = plt.subplots(figsize=(7, 4.6))
        for t in tools:
            pts = sorted((r["size_bytes"] / 1e6, max(r["working_mem_MiB"], 0.1)) for r in sel if r["tool"] == t)
            if pts:
                ax.plot(*zip(*pts), color=TOOL_COLOR[t], marker=TOOL_MARKER[t], markersize=6, linewidth=2,
                        label=t, markeredgecolor="white", markeredgewidth=1)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlabel("GBFF file size (MB, log scale)")
        ax.set_ylabel("peak RSS above start-up (MiB, log scale)")
        ax.set_title(f"Memory vs. file size — task: {task}", loc="left")
        ax.legend(ncol=3, loc="upper left")
        p = resdir / f"fig_memory_vs_size_{task}.png"
        fig.savefig(p)
        plt.close(fig)
        made.append(p)

    # 4. heavy set: median time per tool and file (horizontal bars, small multiples)
    heavy = [r for r in rows if r["set"] == "heavy" and r.get("median_s")]
    accs = sorted({r["accession"] for r in heavy}, key=lambda a: next(r["size_bytes"] for r in heavy if r["accession"] == a))
    if accs:
        fig, axes = plt.subplots(1, len(accs), figsize=(4.2 * len(accs), 3.6), squeeze=False)
        for ax, acc in zip(axes[0], accs):
            sel = [r for r in heavy if r["accession"] == acc]
            sel.sort(key=lambda r: r["median_s"], reverse=True)
            ax.barh([r["tool"] for r in sel], [r["median_s"] for r in sel],
                    color=[TOOL_COLOR.get(r["tool"], "#999") for r in sel], height=0.6)
            for i, r in enumerate(sel):
                ax.text(r["median_s"], i, " " + fmt_time(r["median_s"]), va="center", color=TEXT, fontsize=8)
            mb = sel[0]['size_bytes'] / 1e6
            ax.set_title(f"{acc} ({mb:,.0f} MB)" if mb >= 10 else f"{acc} ({mb:.2f} MB)", loc="left", fontsize=10)
            ax.set_xlabel("median parse time (s)")
            ax.grid(axis="y", visible=False)
            ax.margins(x=0.35)
        fig.suptitle("Heavy test — full parse only", x=0.01, ha="left", color=TEXT)
        p = resdir / "fig_heavy_parse.png"
        fig.savefig(p)
        plt.close(fig)
        made.append(p)
    return made


# --------------------------------------------------------------------------
def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("resdir")
    ap.add_argument("--baseline", default="biopython")
    a = ap.parse_args(argv)
    resdir = Path(a.resdir)
    agg = load(resdir)
    rows = sorted((stats_row(v) for v in agg.values()), key=sort_key)
    write_csv(resdir / "runs.csv", rows)

    by_key = {(r["tool"], r["task"], r["accession"]): r for r in rows}
    speed = []
    for r in rows:
        b = by_key.get((a.baseline, r["task"], r["accession"]))
        if not b or not r.get("median_s") or not b.get("median_s"):
            continue
        lo, hi = boot_ratio_ci(agg[(a.baseline, r["task"], r["accession"])]["times"],
                               agg[(r["tool"], r["task"], r["accession"])]["times"])
        speed.append({"task": r["task"], "set": r["set"], "group": r["group"], "accession": r["accession"],
                      "size_bytes": r["size_bytes"], "tool": r["tool"], "median_s": r["median_s"],
                      "baseline_median_s": b["median_s"], "speedup": b["median_s"] / r["median_s"],
                      "ci95_lo": lo, "ci95_hi": hi, "same_output": r["check"] in ("MATCH", "VALID_JSON")})
    write_csv(resdir / "speedup.csv", speed)

    groups_rows = []
    by_grp = defaultdict(list)
    for s in speed:
        by_grp[(s["tool"], s["task"], s["group"])].append(s["speedup"])
        by_grp[(s["tool"], s["task"], "ALL")].append(s["speedup"])
    for (tool, task, grp), v in sorted(by_grp.items(), key=lambda kv: (kv[0][1], kv[0][2], kv[0][0])):
        groups_rows.append({"task": task, "group": grp, "tool": tool, "files": len(v),
                            "geomean_speedup": gmean(v), "min_speedup": min(v), "max_speedup": max(v)})
    write_csv(resdir / "speedup_groups.csv", groups_rows)

    scaling = []
    for tool in TOOL_ORDER:
        for task in sorted({r["task"] for r in rows}):
            sel = [r for r in rows if r["tool"] == tool and r["task"] == task and r.get("median_s")]
            if len(sel) < 3:
                continue
            k, c, r2 = loglog_fit([r["size_bytes"] for r in sel], [r["median_s"] for r in sel])
            nf = [r for r in sel if str(r["n_features"]).isdigit()]
            kf, _, r2f = loglog_fit([int(r["n_features"]) for r in nf], [r["median_s"] for r in nf])
            span = max(r["size_bytes"] for r in sel) / min(r["size_bytes"] for r in sel)
            scaling.append({"tool": tool, "task": task, "files": len(sel), "size_span_x": span,
                            "slope_vs_size": k, "r2_size": r2, "slope_vs_features": kf, "r2_features": r2f})
    write_csv(resdir / "scaling.csv", scaling)

    figs = figures(resdir, rows, speed, groups_rows, a.baseline)

    # ---------------- summary.md
    env = {}
    if (resdir / "environment.json").exists():
        env = json.loads((resdir / "environment.json").read_text())
    L = [f"# GBFF parser benchmark — {resdir.name}", ""]
    if env:
        L += [f"- host: `{env.get('host')}` · {env.get('cpu_model', '')} · {env.get('cpu_count')} CPUs"
              f" · {fmt((env.get('mem_total_kb') or 0) / 2**20, 1)} GiB RAM", f"- platform: {env.get('platform')}",
              f"- started: {env.get('started')}", ""]
    vers = sorted({(r["tool"], r["tool_version"]) for r in rows if r.get("tool_version")})
    L += ["**Tool versions:** " + ", ".join(f"{t} {v}" for t, v in vers), ""]

    for task in sorted({r["task"] for r in rows}):
        L += [f"## Task: {task}", "",
              "| group | record | size | tool | median (95% CI) | speed-up vs " + a.baseline +
              " | MB/s | peak RSS | Δ RSS | CPU % | n | output check |",
              "|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---|"]
        sp = {(s["tool"], s["accession"]): s for s in speed if s["task"] == task}
        for r in [r for r in rows if r["task"] == task]:
            s = sp.get((r["tool"], r["accession"]))
            sptxt = f"{s['speedup']:.2f}× ({fmt(s['ci95_lo'])}–{fmt(s['ci95_hi'])})" if s else "–"
            if not r.get("median_s"):
                L.append(f"| {r['group']} | {r['accession']} | {fmt((r['size_bytes'] or 0) / 1e6)} MB | {r['tool']} "
                         f"| **{r['check']}** | – | – | – | – | – | 0 | {r['check_note'][:80]} |")
                continue
            L.append(
                f"| {r['group']} | {r['accession']} | {fmt(r['size_bytes'] / 1e6)} MB | {r['tool']} | "
                f"{fmt_time(r['median_s'])} ({fmt_time(r['median_ci_lo'])}–{fmt_time(r['median_ci_hi'])}) | "
                f"{sptxt} | {fmt(r['throughput_MBps'], 1)} | {fmt(r['peak_rss_MiB'], 0)} MiB | "
                f"{fmt(r['working_mem_MiB'], 0)} MiB | {fmt(r['cpu_util_pct'], 0)} | {r['n']} | {r['check']} |")
        L.append("")
        g = [x for x in groups_rows if x["task"] == task]
        if g:
            L += [f"### Geometric-mean speed-up vs {a.baseline} — {task}", "",
                  "| tool | " + " | ".join(x for x in GROUP_ORDER + ["ALL"] if any(y["group"] == x for y in g)) + " |",
                  "|---|" + "---:|" * len({y["group"] for y in g})]
            cols = [x for x in GROUP_ORDER + ["ALL"] if any(y["group"] == x for y in g)]
            for tool in [t for t in TOOL_ORDER if any(y["tool"] == t for y in g)]:
                vals = []
                for c in cols:
                    v = next((y["geomean_speedup"] for y in g if y["tool"] == tool and y["group"] == c), None)
                    vals.append(f"{v:.2f}×" if v else "–")
                L.append(f"| {tool} | " + " | ".join(vals) + " |")
            L.append("")
    if scaling:
        L += ["## Empirical scaling (light set)", "",
              "Slope k of log10(time) = k·log10(size) + c. k≈1 linear; k<1 means fixed costs still dominate "
              "small files. O(n) vs O(n log n) cannot be told apart over this range.", "",
              "| tool | task | files | size span | k (size) | R² | k (features) | R² |",
              "|---|---|---:|---:|---:|---:|---:|---:|"]
        for s in scaling:
            L.append(f"| {s['tool']} | {s['task']} | {s['files']} | {fmt(s['size_span_x'], 0)}× | "
                     f"{fmt(s['slope_vs_size'])} | {fmt(s['r2_size'], 3)} | {fmt(s['slope_vs_features'])} | "
                     f"{fmt(s['r2_features'], 3)} |")
        L.append("")
    diffs = [r for r in rows if r["check"] not in ("MATCH", "VALID_JSON", "NO_REFERENCE")]
    if diffs:
        L += ["## Output differences and failures", "",
              "A speed-up only compares equal work when the outputs match; these rows need a comment in the thesis.", ""]
        for r in diffs:
            L.append(f"- **{r['tool']}** / {r['task']} / {r['accession']}: {r['check']} — {r['check_note']}")
        L.append("")
    if figs:
        L += ["## Figures", ""] + [f"![{p.stem}]({p.name})" for p in figs] + [""]
    (resdir / "summary.md").write_text("\n".join(L))
    print(f"wrote {resdir / 'summary.md'} ({len(rows)} rows, {len(figs)} figures)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
