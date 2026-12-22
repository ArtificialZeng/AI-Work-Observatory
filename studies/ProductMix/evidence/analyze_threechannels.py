#!/usr/bin/env python3
"""Offline audit of 3-way product rank-order persistence across GLOBAL O*NET tasks (2026-04..2026-10)."""

import csv
from decimal import Decimal
from itertools import permutations

MONTHS = [f"2026-{m:02d}" for m in range(4, 11)]
LATER_MONTHS = MONTHS[1:]
PRODUCTS = [
    ("api", "1p_api_shares.csv"),
    ("ai", "claude_ai_shares.csv"),
    ("code", "claude_code_shares.csv"),
]
PERMS = [
    ("ai", "api", "code"),
    ("api", "ai", "code"),
    ("code", "ai", "api"),
    ("ai", "code", "api"),
    ("api", "code", "ai"),
    ("code", "api", "ai"),
]

GAP_STRICT = Decimal("0.01")  # strict order x_A > x_B > x_C on 0.01pp grid
GAP_ROBUST = Decimal("0.02")  # robust to +-0.005pp rounding on each value: (x_A - 0.005) > (x_B + 0.005) => x_A - x_B > 0.01 => >= 0.02


def perm_label(perm):
    return ">".join(perm)


def load_data():
    data = {p: {m: {} for m in MONTHS} for p, _ in PRODUCTS}
    for p, fn in PRODUCTS:
        with open(fn, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if (
                    r["geography"] == "GLOBAL"
                    and r["category"] == "onet"
                    and r["month"] in data[p]
                ):
                    m = r["month"]
                    tid = r["id"]
                    if tid in data[p][m]:
                        raise ValueError(f"Duplicate {p} {m} {tid}")
                    data[p][m][tid] = Decimal(r["share_pct"])
    return data


def classify_month(data, m, tid, min_gap):
    v = {p: data[p][m][tid] for p, _ in PRODUCTS}
    for A, B, C in PERMS:
        if v[A] - v[B] >= min_gap and v[B] - v[C] >= min_gap:
            return (A, B, C)
    return None


def holds_perm(data, m, tid, perm, min_gap):
    A, B, C = perm
    vA, vB, vC = data[A][m][tid], data[B][m][tid], data[C][m][tid]
    return (vA - vB >= min_gap) and (vB - vC >= min_gap)


def main():
    data = load_data()
    m_inters = {
        m: set(data["api"][m]) & set(data["ai"][m]) & set(data["code"][m])
        for m in MONTHS
    }
    apr_inter = sorted(m_inters["2026-04"], key=lambda x: int(x) if x.isdigit() else 10**12)
    all7_inter = set.intersection(*m_inters.values())

    # 1. Permutation sample sizes in April (Apr-visible n=1280 vs All-7m-common n=1173)
    perm_summary_rows = []
    for scope_name, scope_set in [
        ("apr_visible_1280", set(apr_inter)),
        ("all7m_common_1173", all7_inter),
    ]:
        tids = [t for t in apr_inter if t in scope_set]
        for perm in PERMS:
            p_str = perm_label(perm)
            apr_s_ids = [t for t in tids if classify_month(data, "2026-04", t, GAP_STRICT) == perm]
            apr_r_ids = [t for t in tids if classify_month(data, "2026-04", t, GAP_ROBUST) == perm]

            # Persistence across all 6 later months (May..Oct)
            unk_any_s = [t for t in apr_s_ids if t not in all7_inter]
            strict_all6 = [
                t for t in apr_s_ids
                if t in all7_inter and all(holds_perm(data, m, t, perm, GAP_STRICT) for m in LATER_MONTHS)
            ]
            # Strict Apr cohort that holds robust gap>=0.02 in all 6 later months
            strict_to_rob_all6 = [
                t for t in apr_s_ids
                if t in all7_inter and all(holds_perm(data, m, t, perm, GAP_ROBUST) for m in LATER_MONTHS)
            ]
            # Robust Apr cohort (gap>=0.02 in Apr) that holds robust gap>=0.02 in all 6 later months (i.e. all 7 months)
            unk_any_r = [t for t in apr_r_ids if t not in all7_inter]
            rob_all7 = [
                t for t in apr_r_ids
                if t in all7_inter and all(holds_perm(data, m, t, perm, GAP_ROBUST) for m in LATER_MONTHS)
            ]
            rob_to_strict_all6 = [
                t for t in apr_r_ids
                if t in all7_inter and all(holds_perm(data, m, t, perm, GAP_STRICT) for m in LATER_MONTHS)
            ]
            # Tolerance-compatible (not refuted within +-0.005pp: x_A - x_B >= -0.01, x_B - x_C >= -0.01, x_A - x_C >= -0.01)
            A, B, C = perm
            tol_compat_all6 = [
                t for t in apr_s_ids
                if t in all7_inter and all(
                    (data[A][m][t] - data[B][m][t] >= Decimal("-0.01"))
                    and (data[B][m][t] - data[C][m][t] >= Decimal("-0.01"))
                    and (data[A][m][t] - data[C][m][t] >= Decimal("-0.01"))
                    for m in LATER_MONTHS
                )
            ]

            perm_summary_rows.append(
                {
                    "scope": scope_name,
                    "permutation": p_str,
                    "apr_strict_n": len(apr_s_ids),
                    "apr_strict_unknown_any_later": len(unk_any_s),
                    "strict_hold_all6": len(strict_all6),
                    "strict_hold_all6_pct_of_apr": f"{(100.0 * len(strict_all6) / len(apr_s_ids)) if apr_s_ids else 0.0:.2f}",
                    "tol_compat_hold_all6": len(tol_compat_all6),
                    "apr_robust_n": len(apr_r_ids),
                    "apr_robust_unknown_any_later": len(unk_any_r),
                    "robust_hold_all7": len(rob_all7),
                    "robust_hold_all7_pct_of_apr_rob": f"{(100.0 * len(rob_all7) / len(apr_r_ids)) if apr_r_ids else 0.0:.2f}",
                    "apr_rob_hold_strict_all6": len(rob_to_strict_all6),
                    "apr_strict_hold_rob_all6": len(strict_to_rob_all6),
                }
            )

        # Add TOTAL_ORDERED and TIES rows
        apr_s_tot = [t for t in tids if classify_month(data, "2026-04", t, GAP_STRICT) is not None]
        apr_r_tot = [t for t in tids if classify_month(data, "2026-04", t, GAP_ROBUST) is not None]
        ties_tot = len(tids) - len(apr_s_tot)
        all_zero_tot = sum(
            1 for t in tids
            if data["api"]["2026-04"][t] == 0 and data["ai"]["2026-04"][t] == 0 and data["code"]["2026-04"][t] == 0
        )
        sub_rows = [r for r in perm_summary_rows if r["scope"] == scope_name]
        perm_summary_rows.append(
            {
                "scope": scope_name,
                "permutation": "TOTAL_ORDERED",
                "apr_strict_n": len(apr_s_tot),
                "apr_strict_unknown_any_later": sum(r["apr_strict_unknown_any_later"] for r in sub_rows),
                "strict_hold_all6": sum(r["strict_hold_all6"] for r in sub_rows),
                "strict_hold_all6_pct_of_apr": f"{100.0 * sum(r['strict_hold_all6'] for r in sub_rows) / len(apr_s_tot):.2f}",
                "tol_compat_hold_all6": sum(r["tol_compat_hold_all6"] for r in sub_rows),
                "apr_robust_n": len(apr_r_tot),
                "apr_robust_unknown_any_later": sum(r["apr_robust_unknown_any_later"] for r in sub_rows),
                "robust_hold_all7": sum(r["robust_hold_all7"] for r in sub_rows),
                "robust_hold_all7_pct_of_apr_rob": f"{100.0 * sum(r['robust_hold_all7'] for r in sub_rows) / len(apr_r_tot):.2f}",
                "apr_rob_hold_strict_all6": sum(r["apr_rob_hold_strict_all6"] for r in sub_rows),
                "apr_strict_hold_rob_all6": sum(r["apr_strict_hold_rob_all6"] for r in sub_rows),
            }
        )
        perm_summary_rows.append(
            {
                "scope": scope_name,
                "permutation": f"APR_TIES(all_zero={all_zero_tot})",
                "apr_strict_n": ties_tot,
                "apr_strict_unknown_any_later": sum(1 for t in tids if classify_month(data, "2026-04", t, GAP_STRICT) is None and t not in all7_inter),
                "strict_hold_all6": 0,
                "strict_hold_all6_pct_of_apr": "0.00",
                "tol_compat_hold_all6": 0,
                "apr_robust_n": len(tids) - len(apr_r_tot),
                "apr_robust_unknown_any_later": sum(1 for t in tids if classify_month(data, "2026-04", t, GAP_ROBUST) is None and t not in all7_inter),
                "robust_hold_all7": 0,
                "robust_hold_all7_pct_of_apr_rob": "0.00",
                "apr_rob_hold_strict_all6": 0,
                "apr_strict_hold_rob_all6": 0,
            }
        )

    with open("threechannels_perm_summary.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(perm_summary_rows[0].keys()))
        w.writeheader()
        w.writerows(perm_summary_rows)

    # 2. Month-by-month verification table (both Apr-visible 1280 and All-7m-common 1173, plus cross-sectional monthly visible counts)
    monthly_rows = []
    for scope_name, scope_set in [
        ("apr_visible_1280", set(apr_inter)),
        ("all7m_common_1173", all7_inter),
    ]:
        tids = [t for t in apr_inter if t in scope_set]
        for m in LATER_MONTHS:
            for perm in PERMS + [("TOTAL_ORDERED",)]:
                if perm == ("TOTAL_ORDERED",):
                    apr_s = [t for t in tids if classify_month(data, "2026-04", t, GAP_STRICT) is not None]
                    apr_r = [t for t in tids if classify_month(data, "2026-04", t, GAP_ROBUST) is not None]
                    p_str = "TOTAL_ORDERED"
                else:
                    apr_s = [t for t in tids if classify_month(data, "2026-04", t, GAP_STRICT) == perm]
                    apr_r = [t for t in tids if classify_month(data, "2026-04", t, GAP_ROBUST) == perm]
                    p_str = perm_label(perm)

                s_unk = s_hold = s_hold_rob = s_tol = s_fail = 0
                for t in apr_s:
                    p_t = classify_month(data, "2026-04", t, GAP_STRICT)
                    if t not in m_inters[m]:
                        s_unk += 1
                    else:
                        if holds_perm(data, m, t, p_t, GAP_STRICT):
                            s_hold += 1
                        else:
                            s_fail += 1
                        if holds_perm(data, m, t, p_t, GAP_ROBUST):
                            s_hold_rob += 1
                        A, B, C = p_t
                        if (
                            data[A][m][t] - data[B][m][t] >= Decimal("-0.01")
                            and data[B][m][t] - data[C][m][t] >= Decimal("-0.01")
                            and data[A][m][t] - data[C][m][t] >= Decimal("-0.01")
                        ):
                            s_tol += 1

                r_unk = r_hold_rob = r_hold_strict = r_fail_rob = 0
                for t in apr_r:
                    p_t = classify_month(data, "2026-04", t, GAP_ROBUST)
                    if t not in m_inters[m]:
                        r_unk += 1
                    else:
                        if holds_perm(data, m, t, p_t, GAP_ROBUST):
                            r_hold_rob += 1
                        else:
                            r_fail_rob += 1
                        if holds_perm(data, m, t, p_t, GAP_STRICT):
                            r_hold_strict += 1

                monthly_rows.append(
                    {
                        "scope": scope_name,
                        "month": m,
                        "permutation": p_str,
                        "apr_strict_n": len(apr_s),
                        "strict_visible": len(apr_s) - s_unk,
                        "strict_unknown": s_unk,
                        "strict_hold": s_hold,
                        "strict_fail": s_fail,
                        "strict_hold_at_rob02": s_hold_rob,
                        "strict_tol_compat": s_tol,
                        "apr_robust_n": len(apr_r),
                        "robust_visible": len(apr_r) - r_unk,
                        "robust_unknown": r_unk,
                        "robust_hold_rob02": r_hold_rob,
                        "robust_fail_rob02": r_fail_rob,
                        "robust_hold_strict01": r_hold_strict,
                    }
                )

    with open("threechannels_monthly_retention.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(monthly_rows[0].keys()))
        w.writeheader()
        w.writerows(monthly_rows)

    # 3. Cross-sectional monthly visible counts (for full disclosure of each month's own visible 3-way intersection)
    cs_rows = []
    for m in MONTHS:
        inter_tids = sorted(m_inters[m], key=lambda x: int(x) if x.isdigit() else 10**12)
        row = {"month": m, "visible_3way_n": len(inter_tids)}
        s_tot = r_tot = 0
        for perm in PERMS:
            p_str = perm_label(perm)
            sc = sum(1 for t in inter_tids if classify_month(data, m, t, GAP_STRICT) == perm)
            rc = sum(1 for t in inter_tids if classify_month(data, m, t, GAP_ROBUST) == perm)
            row[f"strict_{p_str}"] = sc
            row[f"robust_{p_str}"] = rc
            s_tot += sc
            r_tot += rc
        row["strict_total"] = s_tot
        row["strict_ties"] = len(inter_tids) - s_tot
        row["robust_total"] = r_tot
        cs_rows.append(row)

    with open("threechannels_cross_section_monthly.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(cs_rows[0].keys()))
        w.writeheader()
        w.writerows(cs_rows)

    # 4. Top tasks by minimum pairwise difference across all 7 months
    gap_rows = []
    for t in sorted(all7_inter, key=lambda x: int(x) if x.isdigit() else 10**12):
        apr_perm = classify_month(data, "2026-04", t, GAP_STRICT)
        # Minimum unordered pairwise absolute gap across all 7 months
        min_abs_gap = min(
            min(
                abs(data["api"][m][t] - data["ai"][m][t]),
                abs(data["api"][m][t] - data["code"][m][t]),
                abs(data["ai"][m][t] - data["code"][m][t]),
            )
            for m in MONTHS
        )
        # Minimum ordered adjacent gap for the April strict permutation across all 7 months
        if apr_perm is not None:
            A, B, C = apr_perm
            min_ord_gap = min(
                min(data[A][m][t] - data[B][m][t], data[B][m][t] - data[C][m][t])
                for m in MONTHS
            )
            same_perm_all7 = all(holds_perm(data, m, t, apr_perm, GAP_STRICT) for m in MONTHS)
            rob_perm_all7 = all(holds_perm(data, m, t, apr_perm, GAP_ROBUST) for m in MONTHS)
            p_str = perm_label(apr_perm)
        else:
            min_ord_gap = Decimal("0.00")
            same_perm_all7 = False
            rob_perm_all7 = False
            p_str = "TIE_IN_APR"

        # Find which month & pair attains min_abs_gap
        bottleneck_m = ""
        bottleneck_pair = ""
        for m in MONTHS:
            pairs_m = [
                ("api-ai", abs(data["api"][m][t] - data["ai"][m][t])),
                ("api-code", abs(data["api"][m][t] - data["code"][m][t])),
                ("ai-code", abs(data["ai"][m][t] - data["code"][m][t])),
            ]
            for pn, g in pairs_m:
                if g == min_abs_gap and not bottleneck_m:
                    bottleneck_m = m
                    bottleneck_pair = pn

        gap_rows.append(
            {
                "id": t,
                "apr_permutation": p_str,
                "same_strict_all7": "YES" if same_perm_all7 else "NO",
                "same_robust_all7": "YES" if rob_perm_all7 else "NO",
                "min_pairwise_abs_gap_7m_pp": f"{min_abs_gap:.2f}",
                "min_ordered_gap_7m_pp": f"{min_ord_gap:.2f}",
                "bottleneck_month": bottleneck_m,
                "bottleneck_pair": bottleneck_pair,
                "apr_api_ai_code": f"{data['api']['2026-04'][t]}/{data['ai']['2026-04'][t]}/{data['code']['2026-04'][t]}",
                "oct_api_ai_code": f"{data['api']['2026-10'][t]}/{data['ai']['2026-10'][t]}/{data['code']['2026-10'][t]}",
                "_sort_abs": min_abs_gap,
                "_sort_ord": min_ord_gap,
            }
        )

    gap_rows.sort(key=lambda r: (-r["_sort_abs"], -r["_sort_ord"], int(r["id"]) if r["id"].isdigit() else 10**12))
    top_gap_out = []
    for idx, r in enumerate(gap_rows[:30], start=1):
        out = {"rank": idx}
        for k, v in r.items():
            if not k.startswith("_"):
                out[k] = v
        top_gap_out.append(out)

    with open("threechannels_top_min_gaps.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(top_gap_out[0].keys()))
        w.writeheader()
        w.writerows(top_gap_out)

    # Print comprehensive verification summary
    print("=== 1. PERMUTATION SUMMARY (Apr-visible 1280 vs All-7m-common 1173) ===")
    for r in perm_summary_rows:
        print(
            f"  {r['scope']:17s} | {r['permutation']:22s} | "
            f"apr_s={r['apr_strict_n']:3d} (unk={r['apr_strict_unknown_any_later']:2d}, s_all6={r['strict_hold_all6']:3d} [{r['strict_hold_all6_pct_of_apr']:>5s}%], s->r_all6={r['apr_strict_hold_rob_all6']:3d}, tol_all6={r['tol_compat_hold_all6']:3d}) | "
            f"apr_r={r['apr_robust_n']:3d} (unk={r['apr_robust_unknown_any_later']:2d}, r_all7={r['robust_hold_all7']:3d} [{r['robust_hold_all7_pct_of_apr_rob']:>5s}%])"
        )

    print("\n=== 2. MONTHLY TOTAL_ORDERED RETENTION ===")
    for r in monthly_rows:
        if r["permutation"] == "TOTAL_ORDERED":
            print(
                f"  {r['scope']:17s} | {r['month']} | "
                f"strict: vis={r['strict_visible']}/{r['apr_strict_n']} unk={r['strict_unknown']:2d} hold={r['strict_hold']} hold_rob02={r['strict_hold_at_rob02']} tol={r['strict_tol_compat']} | "
                f"robust: vis={r['robust_visible']}/{r['apr_robust_n']} unk={r['robust_unknown']:2d} hold_rob02={r['robust_hold_rob02']} hold_s01={r['robust_hold_strict01']}"
            )

    print("\n=== 3. TOP 15 TASKS BY MIN PAIRWISE GAP ACROSS 7 MONTHS ===")
    for r in top_gap_out[:15]:
        print(
            f"  #{r['rank']:2d} id={r['id']:>6s} | {r['apr_permutation']:13s} | "
            f"same7={r['same_strict_all7']} | min_abs={r['min_pairwise_abs_gap_7m_pp']}pp min_ord={r['min_ordered_gap_7m_pp']}pp "
            f"({r['bottleneck_month']} {r['bottleneck_pair']}) | Apr={r['apr_api_ai_code']} Oct={r['oct_api_ai_code']}"
        )


if __name__ == "__main__":
    main()
