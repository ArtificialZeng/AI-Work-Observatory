#!/usr/bin/env python3
"""Offline Total Variation Distance (TVD) analysis across three public usage-share datasets."""

import csv
import os
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FILES = {
    "1p_api": "1p_api_shares.csv",
    "claude_ai": "claude_ai_shares.csv",
    "claude_code": "claude_code_shares.csv",
}
CATEGORIES = ["onet", "soc_occupation", "major"]
PAIRS = [
    ("1p_api", "claude_ai"),
    ("1p_api", "claude_code"),
    ("claude_ai", "claude_code"),
]


def load_global_shares():
    data = {p: defaultdict(dict) for p in FILES}  # data[prod][(month, cat)][id] = float
    dups = {p: 0 for p in FILES}
    months_by_prod = {p: set() for p in FILES}

    for prod, fn in FILES.items():
        path = os.path.join(BASE_DIR, fn)
        with open(path, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row["level"].strip() != "global":
                    continue
                cat = row["category"].strip()
                if cat not in CATEGORIES:
                    continue
                m = row["month"].strip()
                iid = row["id"].strip()
                val = float(row["share_pct"])
                months_by_prod[prod].add(m)
                key = (m, cat)
                if iid in data[prod][key]:
                    dups[prod] += 1
                    data[prod][key][iid] += val
                else:
                    data[prod][key][iid] = val

    common_months = sorted(set.intersection(*months_by_prod.values()))
    return data, dups, months_by_prod, common_months


def norm_dict(d):
    s = sum(d.values())
    if s <= 0:
        return {}, s
    return {k: v / s for k, v in d.items()}, s


def tvd_and_drivers(raw_a, raw_b, exclude_ids=None, restrict_intersection=False):
    if restrict_intersection:
        keys = sorted(set(raw_a.keys()) & set(raw_b.keys()))
        sub_a = {k: raw_a[k] for k in keys}
        sub_b = {k: raw_b[k] for k in keys}
    else:
        sub_a = raw_a
        sub_b = raw_b

    if exclude_ids:
        sub_a = {k: v for k, v in sub_a.items() if k not in exclude_ids}
        sub_b = {k: v for k, v in sub_b.items() if k not in exclude_ids}

    pa, sum_a = norm_dict(sub_a)
    pb, sum_b = norm_dict(sub_b)
    all_keys = set(pa.keys()) | set(pb.keys())
    diffs = []
    for k in all_keys:
        va = pa.get(k, 0.0)
        vb = pb.get(k, 0.0)
        d = abs(va - vb)
        diffs.append((d, k, va, vb, va - vb))
    diffs.sort(reverse=True, key=lambda x: x[0])
    total_abs = sum(x[0] for x in diffs)
    tvd = 0.5 * total_abs

    # Min k items explaining >= 50% of total_abs gap
    cum = 0.0
    k50 = 0
    if total_abs > 0:
        for idx, x in enumerate(diffs, 1):
            cum += x[0]
            if cum >= 0.5 * total_abs - 1e-15:
                k50 = idx
                break
    return tvd, k50, len(all_keys), len(set(sub_a.keys()) & set(sub_b.keys())), diffs


def top_k_ids(raw_d, k):
    items = sorted(raw_d.items(), key=lambda x: (-x[1], x[0]))
    return {x[0] for x in items[:k]}


def main():
    data, dups, months_by_prod, common_months = load_global_shares()
    print("DUPLICATES (global, onet/soc/major):", dups)
    print("COMMON_MONTHS:", common_months)

    # Check total published share ranges per (prod, category)
    print("\n=== PUBLISHED TOTAL SHARE (%) RANGES (GLOBAL, COMMON MONTHS) ===")
    for prod in FILES:
        for cat in CATEGORIES:
            totals = [sum(data[prod][(m, cat)].values()) for m in common_months]
            n_ids = [len(data[prod][(m, cat)]) for m in common_months]
            print(f"  {prod:11s} | {cat:14s} | sum_min={min(totals):.2f} sum_max={max(totals):.2f} | n_ids={min(n_ids)}..{max(n_ids)}")

    # Compute baseline & sensitivities for every (month, pair, category)
    baseline_rows = []
    sens_rows = []
    tvd_lookup = {}  # (setting, month, pair_label, cat) -> tvd
    drivers_rows = []

    settings = ["baseline", "intersection", "drop_top1", "drop_top5", "drop_top10"]

    for m in common_months:
        for pa, pb in PAIRS:
            plabel = f"{pa}_vs_{pb}"
            for cat in CATEGORIES:
                ra = data[pa][(m, cat)]
                rb = data[pb][(m, cat)]

                # Baseline
                tvd_b, k50, n_union, n_inter, diffs = tvd_and_drivers(ra, rb)
                tvd_lookup[("baseline", m, plabel, cat)] = tvd_b
                top3 = ";".join(f"{x[1]}:{x[4]*100:+.2f}pp" for x in diffs[:3])
                baseline_rows.append({
                    "month": m,
                    "pair": plabel,
                    "category": cat,
                    "n_union": n_union,
                    "n_intersection": n_inter,
                    "tvd": round(tvd_b, 6),
                    "tvd_pct": round(tvd_b * 100.0, 2),
                    "k_explain_50pct": k50,
                    "k50_share_of_union_pct": round(k50 / n_union * 100.0, 2) if n_union else 0.0,
                    "top3_signed_diff": top3,
                })

                # Record top 5 drivers for baseline
                for rank, (d, iid, va, vb, sd) in enumerate(diffs[:5], 1):
                    drivers_rows.append({
                        "month": m,
                        "pair": plabel,
                        "category": cat,
                        "rank": rank,
                        "id": iid,
                        "share_a_pct": round(va * 100.0, 4),
                        "share_b_pct": round(vb * 100.0, 4),
                        "diff_a_minus_b_pp": round(sd * 100.0, 4),
                        "gap_share_pct": round(d / (2.0 * tvd_b) * 100.0, 2) if tvd_b > 0 else 0.0,
                    })

                # Sensitivities
                t_int, k50_int, nu_int, _, _ = tvd_and_drivers(ra, rb, restrict_intersection=True)
                tvd_lookup[("intersection", m, plabel, cat)] = t_int
                sens_rows.append({
                    "month": m, "pair": plabel, "category": cat, "setting": "intersection",
                    "n_items": nu_int, "tvd": round(t_int, 6), "delta_vs_base": round(t_int - tvd_b, 6),
                    "k_explain_50pct": k50_int,
                })

                for k in (1, 5, 10):
                    excl = top_k_ids(ra, k) | top_k_ids(rb, k)
                    tk, k50_k, nu_k, _, _ = tvd_and_drivers(ra, rb, exclude_ids=excl)
                    sname = f"drop_top{k}"
                    tvd_lookup[(sname, m, plabel, cat)] = tk
                    sens_rows.append({
                        "month": m, "pair": plabel, "category": cat, "setting": sname,
                        "n_items": nu_k, "tvd": round(tk, 6), "delta_vs_base": round(tk - tvd_b, 6),
                        "k_explain_50pct": k50_k,
                    })

    # Write detailed CSVs
    def write_csv(name, rows):
        p = os.path.join(BASE_DIR, name)
        with open(p, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
        return p

    p_yr = write_csv("appdistance_monthly_pairs.csv", baseline_rows)
    p_dr = write_csv("appdistance_top_drivers.csv", drivers_rows)

    # Check monotonicity: onet >= soc_occupation >= major across all 21 month-pairs per setting
    print("\n=== MONOTONICITY CHECK (onet >= soc_occupation >= major across 21 month-pairs) ===")
    summary_rows = []
    for s in settings:
        n_ok_all = 0
        n_ok_os = 0
        n_ok_sm = 0
        n_ok_om = 0
        worst_os = (1.0, None)  # min (onet - soc)
        worst_sm = (1.0, None)  # min (soc - major)
        worst_om = (1.0, None)  # min (onet - major)
        for m in common_months:
            for pa, pb in PAIRS:
                pl = f"{pa}_vs_{pb}"
                to = tvd_lookup[(s, m, pl, "onet")]
                ts = tvd_lookup[(s, m, pl, "soc_occupation")]
                tm = tvd_lookup[(s, m, pl, "major")]
                d_os = to - ts
                d_sm = ts - tm
                d_om = to - tm
                if d_os >= 0:
                    n_ok_os += 1
                if d_sm >= 0:
                    n_ok_sm += 1
                if d_om >= 0:
                    n_ok_om += 1
                if d_os >= 0 and d_sm >= 0:
                    n_ok_all += 1
                if d_os < worst_os[0]:
                    worst_os = (d_os, (m, pl, to, ts, tm))
                if d_sm < worst_sm[0]:
                    worst_sm = (d_sm, (m, pl, to, ts, tm))
                if d_om < worst_om[0]:
                    worst_om = (d_om, (m, pl, to, ts, tm))
        print(f"  {s:12s}: all_mono={n_ok_all}/21 | o>=s={n_ok_os}/21 s>=m={n_ok_sm}/21 o>=m={n_ok_om}/21")
        print(f"    min(o-s)={worst_os[0]:+.4f} at {worst_os[1][0]} {worst_os[1][1]} (o={worst_os[1][2]:.4f}, s={worst_os[1][3]:.4f})")
        print(f"    min(s-m)={worst_sm[0]:+.4f} at {worst_sm[1][0]} {worst_sm[1][1]} (s={worst_sm[1][3]:.4f}, m={worst_sm[1][4]:.4f})")

    # Build summary table: mean/min/max TVD and mean/min/max k50 per (pair, category) for baseline
    print("\n=== BASELINE SUMMARY (7 MONTHS MEAN [MIN..MAX]) ===")
    for pa, pb in PAIRS:
        pl = f"{pa}_vs_{pb}"
        for cat in CATEGORIES:
            sub = [r for r in baseline_rows if r["pair"] == pl and r["category"] == cat]
            tvds = [r["tvd"] for r in sub]
            k50s = [r["k_explain_50pct"] for r in sub]
            nu_mean = sum(r["n_union"] for r in sub) / len(sub)
            ni_mean = sum(r["n_intersection"] for r in sub) / len(sub)
            mean_t = sum(tvds) / len(tvds)
            print(f"  {pl:24s} | {cat:14s} | TVD={mean_t:.4f} [{min(tvds):.4f}..{max(tvds):.4f}] | k50={min(k50s)}..{max(k50s)} (mean={sum(k50s)/len(k50s):.1f}) | union={nu_mean:.0f} inter={ni_mean:.0f}")
            summary_rows.append({
                "pair": pl,
                "category": cat,
                "n_months": len(sub),
                "mean_union": round(nu_mean, 1),
                "mean_intersection": round(ni_mean, 1),
                "tvd_mean": round(mean_t, 6),
                "tvd_min": round(min(tvds), 6),
                "tvd_max": round(max(tvds), 6),
                "k50_min": min(k50s),
                "k50_max": max(k50s),
                "k50_mean": round(sum(k50s) / len(k50s), 2),
            })

    p_sum = write_csv("appdistance_summary.csv", summary_rows)

    # Sensitivity summary table: mean TVD across 7 months per (setting, pair, category)
    sens_sum_rows = []
    print("\n=== SENSITIVITY MEAN TVD (7 MONTHS) ===")
    for s in settings:
        print(f"  [{s}]")
        for pa, pb in PAIRS:
            pl = f"{pa}_vs_{pb}"
            vals = {}
            for cat in CATEGORIES:
                tvds = [tvd_lookup[(s, m, pl, cat)] for m in common_months]
                vals[cat] = sum(tvds) / len(tvds)
                sens_sum_rows.append({
                    "setting": s,
                    "pair": pl,
                    "category": cat,
                    "tvd_mean": round(vals[cat], 6),
                    "tvd_min": round(min(tvds), 6),
                    "tvd_max": round(max(tvds), 6),
                })
            print(f"    {pl:24s}: onet={vals['onet']:.4f} soc={vals['soc_occupation']:.4f} major={vals['major']:.4f}")

    p_ss = write_csv("appdistance_sensitivity.csv", sens_sum_rows)

    # Print key recurring top driver IDs in baseline onet & major for 2026-10 (latest common month)
    print("\n=== TOP 3 ANONYMOUS DRIVER IDs IN LATEST COMMON MONTH (2026-10) ===")
    for pa, pb in PAIRS:
        pl = f"{pa}_vs_{pb}"
        for cat in CATEGORIES:
            sub = [r for r in drivers_rows if r["month"] == "2026-10" and r["pair"] == pl and r["category"] == cat][:3]
            txt = ", ".join(f"id={r['id']}({r['diff_a_minus_b_pp']:+.2f}pp, {r['gap_share_pct']:.1f}%)" for r in sub)
            print(f"  {pl:24s} | {cat:14s}: {txt}")

    print(f"\nWROTE: {p_yr}")
    print(f"WROTE: {p_sum}")
    print(f"WROTE: {p_ss}")
    print(f"WROTE: {p_dr}")


if __name__ == "__main__":
    main()
