#!/usr/bin/env python3
"""Offline within- vs between-product TVD and previous-month nearest-neighbor analysis."""

import csv
import os
from collections import defaultdict
from itertools import combinations

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FILES = {
    "1p_api": "1p_api_shares.csv",
    "claude_ai": "claude_ai_shares.csv",
    "claude_code": "claude_code_shares.csv",
}
PRODS = ["1p_api", "claude_ai", "claude_code"]
CATEGORIES = ["onet", "soc_occupation", "major"]
MONTHS = ["2026-04", "2026-05", "2026-06", "2026-07", "2026-08", "2026-09", "2026-10"]


def load_data():
    data = {p: defaultdict(dict) for p in PRODS}
    dups = {p: 0 for p in PRODS}
    for p, fn in FILES.items():
        with open(os.path.join(BASE_DIR, fn), newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["level"].strip() != "global":
                    continue
                cat = r["category"].strip()
                if cat not in CATEGORIES:
                    continue
                m = r["month"].strip()
                if m not in MONTHS:
                    continue
                iid = r["id"].strip()
                val = float(r["share_pct"])
                key = (cat, m)
                if iid in data[p][key]:
                    dups[p] += 1
                    data[p][key][iid] += val
                else:
                    data[p][key][iid] = val
    return data, dups


def top_k_labels(d, k):
    items = sorted(d.items(), key=lambda x: (-x[1], x[0]))
    return {x[0] for x in items[:k]}


def calc_tvd(raw_a, raw_b, exclude=None, intersect=False):
    if intersect:
        keys = set(raw_a.keys()) & set(raw_b.keys())
        sa = {k: raw_a[k] for k in keys}
        sb = {k: raw_b[k] for k in keys}
    else:
        sa, sb = raw_a, raw_b

    if exclude:
        sa = {k: v for k, v in sa.items() if k not in exclude}
        sb = {k: v for k, v in sb.items() if k not in exclude}

    tot_a = sum(sa.values())
    tot_b = sum(sb.values())
    if tot_a <= 0 or tot_b <= 0:
        return None
    all_k = set(sa.keys()) | set(sb.keys())
    return 0.5 * sum(abs(sa.get(k, 0.0) / tot_a - sb.get(k, 0.0) / tot_b) for k in all_k)


def main():
    data, dups = load_data()
    print("DUPLICATES:", dups)

    # Precompute union of top-1 and top-10 labels across all 3 products for each (cat, month)
    excl_top = {}
    for cat in CATEGORIES:
        for m in MONTHS:
            excl_top[(1, cat, m)] = set().union(*(top_k_labels(data[p][(cat, m)], 1) for p in PRODS))
            excl_top[(10, cat, m)] = set().union(*(top_k_labels(data[p][(cat, m)], 10) for p in PRODS))

    settings = ["baseline", "drop_top1_union", "drop_top10_union", "intersection"]
    summary_rows = []
    nn_rows = []
    counterexamples = []

    for cat in CATEGORIES:
        print(f"\n================ CATEGORY: {cat} ================")
        for setting in settings:
            within = []
            between = []

            def pair_tvd(p1, m1, p2, m2):
                if setting == "baseline":
                    return calc_tvd(data[p1][(cat, m1)], data[p2][(cat, m2)])
                if setting == "intersection":
                    return calc_tvd(data[p1][(cat, m1)], data[p2][(cat, m2)], intersect=True)
                if setting == "drop_top1_union":
                    ex = excl_top[(1, cat, m1)] | excl_top[(1, cat, m2)]
                    return calc_tvd(data[p1][(cat, m1)], data[p2][(cat, m2)], exclude=ex)
                if setting == "drop_top10_union":
                    ex = excl_top[(10, cat, m1)] | excl_top[(10, cat, m2)]
                    return calc_tvd(data[p1][(cat, m1)], data[p2][(cat, m2)], exclude=ex)
                raise ValueError(setting)

            # Within-product cross-month pairs (3 * 21 = 63)
            for p in PRODS:
                for m1, m2 in combinations(MONTHS, 2):
                    d = pair_tvd(p, m1, p, m2)
                    if d is not None:
                        within.append((d, p, m1, m2))

            # Between-product any-month pairs (3 * 7 * 7 = 147)
            for p1, p2 in combinations(PRODS, 2):
                for m1 in MONTHS:
                    for m2 in MONTHS:
                        d = pair_tvd(p1, m1, p2, m2)
                        if d is not None:
                            between.append((d, p1, m1, p2, m2))

            w_max = max(within, key=lambda x: x[0])
            w_min = min(within, key=lambda x: x[0])
            w_mean = sum(x[0] for x in within) / len(within)
            b_min = min(between, key=lambda x: x[0])
            b_max = max(between, key=lambda x: x[0])
            b_mean = sum(x[0] for x in between) / len(between)
            overlap = (w_max[0] >= b_min[0])
            margin = b_min[0] - w_max[0]

            # Nearest neighbor against immediately preceding month (6 * 3 = 18 queries)
            hits = 0
            ties = 0
            misses = 0
            for idx in range(1, len(MONTHS)):
                m_prev = MONTHS[idx - 1]
                m_curr = MONTHS[idx]
                for p_q in PRODS:
                    dists = {}
                    for p_cand in PRODS:
                        if setting == "baseline":
                            d = calc_tvd(data[p_q][(cat, m_curr)], data[p_cand][(cat, m_prev)])
                        elif setting == "intersection":
                            d = calc_tvd(data[p_q][(cat, m_curr)], data[p_cand][(cat, m_prev)], intersect=True)
                        elif setting == "drop_top1_union":
                            ex = excl_top[(1, cat, m_curr)]
                            d = calc_tvd(data[p_q][(cat, m_curr)], data[p_cand][(cat, m_prev)], exclude=ex)
                        elif setting == "drop_top10_union":
                            ex = excl_top[(10, cat, m_curr)]
                            d = calc_tvd(data[p_q][(cat, m_curr)], data[p_cand][(cat, m_prev)], exclude=ex)
                        dists[p_cand] = d
                    valid_dists = {k: v for k, v in dists.items() if v is not None}
                    min_d = min(valid_dists.values())
                    winners = sorted(k for k, v in valid_dists.items() if abs(v - min_d) <= 1e-12)
                    is_tie = len(winners) > 1
                    is_hit = (winners == [p_q])
                    if is_hit:
                        hits += 1
                    elif is_tie:
                        ties += 1
                    else:
                        misses += 1
                        counterexamples.append({
                            "category": cat,
                            "setting": setting,
                            "month": m_curr,
                            "prev_month": m_prev,
                            "query_prod": p_q,
                            "pred_prod": ",".join(winners),
                            "self_tvd": round(dists[p_q], 6) if dists[p_q] is not None else "",
                            "best_tvd": round(min_d, 6),
                        })
                    nn_rows.append({
                        "category": cat,
                        "setting": setting,
                        "month": m_curr,
                        "prev_month": m_prev,
                        "query_prod": p_q,
                        "d_1p_api": round(dists["1p_api"], 6) if dists["1p_api"] is not None else "",
                        "d_claude_ai": round(dists["claude_ai"], 6) if dists["claude_ai"] is not None else "",
                        "d_claude_code": round(dists["claude_code"], 6) if dists["claude_code"] is not None else "",
                        "winners": ",".join(winners),
                        "is_tie": int(is_tie),
                        "is_self_hit": int(is_hit),
                    })

            total_q = len(PRODS) * (len(MONTHS) - 1)
            acc = hits / total_q * 100.0
            print(
                f"  [{setting:16s}] within=[{w_min[0]:.4f}..{w_max[0]:.4f}] (mean={w_mean:.4f}) | "
                f"between=[{b_min[0]:.4f}..{b_max[0]:.4f}] (mean={b_mean:.4f}) | "
                f"overlap={overlap} margin={margin:+.4f} | NN={hits}/{total_q} ({acc:.2f}%) ties={ties} miss={misses}"
            )
            print(f"    max_within : {w_max[0]:.4f} ({w_max[1]} {w_max[2]} vs {w_max[3]})")
            print(f"    min_between: {b_min[0]:.4f} ({b_min[1]} {b_min[2]} vs {b_min[3]} {b_min[4]})")

            summary_rows.append({
                "category": cat,
                "setting": setting,
                "n_within": len(within),
                "within_min": round(w_min[0], 6),
                "within_mean": round(w_mean, 6),
                "within_max": round(w_max[0], 6),
                "within_max_example": f"{w_max[1]} {w_max[2]} vs {w_max[3]}",
                "n_between": len(between),
                "between_min": round(b_min[0], 6),
                "between_mean": round(b_mean, 6),
                "between_max": round(b_max[0], 6),
                "between_min_example": f"{b_min[1]} {b_min[2]} vs {b_min[3]} {b_min[4]}",
                "overlap": "YES" if overlap else "NO",
                "margin_bmin_minus_wmax": round(margin, 6),
                "nn_hits": hits,
                "nn_total": total_q,
                "nn_ties": ties,
                "nn_misses": misses,
                "nn_acc_pct": round(acc, 2),
            })

    def write_csv(fn, rows):
        p = os.path.join(BASE_DIR, fn)
        with open(p, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
        return p

    p_sum = write_csv("nearestapp_summary.csv", summary_rows)
    p_nn = write_csv("nearestapp_nn_detail.csv", nn_rows)
    if counterexamples:
        p_ce = write_csv("nearestapp_counterexamples.csv", counterexamples)
        print(f"\nCOUNTEREXAMPLES ({len(counterexamples)}):")
        for ce in counterexamples:
            print(" ", ce)
    else:
        p_ce = None
        print("\nCOUNTEREXAMPLES: 0 (100% self-identification across all categories and settings)")

    # Print note about drop_top10_union on major
    print("\n=== MAJOR EXCLUDED COUNTS UNDER drop_top10_union ===")
    for m in MONTHS:
        ex1 = len(excl_top[(1, "major", m)])
        ex10 = len(excl_top[(10, "major", m)])
        n_union = len(set().union(*(data[p][("major", m)].keys() for p in PRODS)))
        print(f"  {m}: union={n_union}, excl_top1={ex1}, excl_top10={ex10}, remaining={n_union-ex10}")

    print(f"\nWROTE: {p_sum}")
    print(f"WROTE: {p_nn}")
    if p_ce:
        print(f"WROTE: {p_ce}")


if __name__ == "__main__":
    main()
