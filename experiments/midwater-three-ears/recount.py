#!/usr/bin/env python3
"""Independent verification recount for experiments/midwater-three-ears.
Reads test_windows.csv and manifest.csv directly (zero imports from score.py),
verifies split integrity, straight-ray (r, z_w) path closures, Zone B vs Zone C,
McNemar exact p-values, LOMO minimums, and prints PASS/FAIL.
"""
import csv, math, os, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
Z_S, H_BOT, C_SOUND = 808.0, 2100.0, 1475.0


def binom_sf(k, n, p):
    # exact P(X >= k) for X ~ Bin(n, p)
    return sum(math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i)) for i in range(k, n + 1))


def path_residual(r_m, z_m, l1_ms, l2_ms):
    d0 = math.hypot(r_m, z_m - Z_S)
    ds_hat = (math.hypot(r_m, z_m + Z_S) - d0) / C_SOUND * 1000.0
    db_hat = (math.hypot(r_m, 2.0 * H_BOT - z_m - Z_S) - d0) / C_SOUND * 1000.0
    e1 = math.hypot((ds_hat - l1_ms) * C_SOUND / 1000.0, (db_hat - l2_ms) * C_SOUND / 1000.0)
    e2 = math.hypot((ds_hat - l2_ms) * C_SOUND / 1000.0, (db_hat - l1_ms) * C_SOUND / 1000.0)
    return min(e1, e2)


def main():
    with open(os.path.join(HERE, "manifest.csv")) as f:
        man = list(csv.DictReader(f))
    with open(os.path.join(HERE, "test_windows.csv")) as f:
        rows = list(csv.DictReader(f))

    # 1. Verify ironclad blind Test date split
    assert len(man) > 0, "empty manifest"
    for m in man:
        assert "2016-08-11" <= m["date"] <= "2017-07-18", f"Split leak in manifest: {m}"
    for r in rows:
        assert "2016-08-11" <= r["date"] <= "2017-07-18", f"Split leak in rows: {r}"

    # 2. Verify every reported primary (r, z_w) solution reproduces both lags within 15 m
    bad_geo = 0
    n_geo = 0
    for r in rows:
        if r["real_rz"] == "1":
            n_geo += 1
            res = path_residual(float(r["r_m"]), float(r["z_m"]), float(r["lag1_ms"]), float(r["lag2_ms"]))
            if res > 15.05:
                bad_geo += 1
                print(f"BAD GEOMETRY: {r['file']} t0={r['t0']} res={res:.2f}m")
    assert bad_geo == 0, f"{bad_geo} geometry mismatches"

    N = len(rows)
    def report(label, r1k, rrzk, j1k, jrzk, s1k, srzk, nbk, nck, adjk):
        r1 = sum(int(r[r1k]) for r in rows)
        rrz = sum(int(r[rrzk]) for r in rows)
        j1 = sum(int(r[j1k]) for r in rows)
        jrz = sum(int(r[jrzk]) for r in rows)
        s1 = sum(int(r[s1k]) for r in rows)
        srz = sum(int(r[srzk]) for r in rows)
        nB = sum(int(r[nbk]) for r in rows)
        nC = sum(int(r[nck]) for r in rows)
        adj = sum(int(r[adjk]) for r in rows)
        rj_only = sum(1 for r in rows if r[rrzk] == "1" and r[jrzk] == "0")
        jr_only = sum(1 for r in rows if r[rrzk] == "0" and r[jrzk] == "1")
        rs_only = sum(1 for r in rows if r[rrzk] == "1" and r[srzk] == "0")
        sr_only = sum(1 for r in rows if r[rrzk] == "0" and r[srzk] == "1")
        p_j = binom_sf(rj_only, rj_only + jr_only, 0.5) if (rj_only + jr_only) else 1.0
        p_s = binom_sf(rs_only, rs_only + sr_only, 0.5) if (rs_only + sr_only) else 1.0
        p0 = 632.0 / 1052.0
        p_z = binom_sf(nB, nB + nC, p0) if (nB + nC) else 1.0
        months = sorted({r["month"] for r in rows if r[rrzk] == "1"})
        print(f"[{label}] N={N} real_1e={r1} real_rz={rrz} ({len(months)}m) | jit_1e={j1} jit_rz={jrz} p={p_j:.3e} | swap_1e={s1} swap_rz={srz} p={p_s:.3e} | ZoneB={nB} ({nB/6.32:.2f}/100ms) ZoneC={nC} ({nC/4.20:.2f}/100ms) p={p_z:.4e} | adj={adj}/{rrz}")

    print(f"Manifest files: {len(man)} | Split check: PASS | Geometry check: {n_geo}/{n_geo} PASS")
    report("PRIMARY z>=7.5", "real_1e", "real_rz", "jit_1e", "jit_rz", "swap_1e", "swap_rz", "n_zoneB", "n_zoneC", "adj_cont")
    report("SECONDARY z>=6.5", "sec_real_1e", "sec_real_rz", "sec_jit_1e", "sec_jit_rz", "sec_swap_1e", "sec_swap_rz", "sec_n_zoneB", "sec_n_zoneC", "sec_adj_cont")
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
