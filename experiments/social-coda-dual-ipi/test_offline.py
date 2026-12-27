#!/usr/bin/env python3
"""Offline synthetic unit tests for T04 (no network access required).

Covers:
1. Genuine <3.74 ms maternal social codas (2.60 ms IPI, P0+P1+P2) -> 4-half pass.
2. Stationary hard-bottom seabed bounce (@crimeacs Track B.1) -> rejected & shift-flagged.
3. Moving-source single-pulse seabed bounce (PR #3794 Line 54 geometry + <3.74 ms social) -> 2-half fools, 4-half & bound reject.
4. float64 chunk-local energy immunity to 1e7 spike before a 20 dB coda.
5. HARP rest-gap splitting (>0.05 s) and fail-closed missing header.
6. T-2994 "one whale or two?" synthetic dual-IPI interleaved codas at one depth.
7. Clean-cut isolation, edge-pinning, noise control, and score.py vs check.py parity.
"""
from __future__ import annotations

import csv
import math
import pathlib
import sys
import tempfile

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import check
import pipeline
import score

SR = 200_000
C = 1500.0


def _ricker(fc: float = 6000.0) -> np.ndarray:
    u = np.pi * fc * np.arange(-100, 101) / SR
    return (1.0 - 2.0 * u * u) * np.exp(-u * u)


def _add_pulse(buf: np.ndarray, t_s: float, amp: float, pulse: np.ndarray) -> None:
    i0 = int(round(t_s * SR)) - len(pulse) // 2
    i1 = i0 + len(pulse)
    if i0 < 0 or i1 > len(buf):
        return
    buf[i0:i1] += amp * pulse


def _add_click_train(buf: np.ndarray, emit_s: np.ndarray, r_m: np.ndarray, z_m: np.ndarray, z_h: float, h_bot: float,
                     ipi_ms: float | None, add_seabed: bool, seabed_amp: float = 0.55) -> None:
    pulse = _ricker()
    for t_e, r, z in zip(emit_s, r_m, z_m):
        d = math.hypot(r, z_h - z)
        e = math.hypot(r, z_h + z)
        for path_len, sgn in ((d, 1.0), (e, -1.0)):
            amp = sgn * (1000.0 / path_len)
            ta = t_e + path_len / C
            _add_pulse(buf, ta, amp, pulse)
            if ipi_ms is not None:
                _add_pulse(buf, ta + ipi_ms / 1000.0, 0.55 * amp, pulse)
                _add_pulse(buf, ta + 2.0 * ipi_ms / 1000.0, 0.25 * amp, pulse)
        if add_seabed:
            db = math.hypot(r, z_h + 2.0 * h_bot - z)
            eb = math.hypot(r, z_h + 2.0 * h_bot + z)
            _add_pulse(buf, t_e + db / C, seabed_amp * (1000.0 / db), pulse)
            _add_pulse(buf, t_e + eb / C, -seabed_amp * (1000.0 / eb), pulse)


def _coda_emits(n_codas: int, clicks_per_coda: int = 8, start_s: float = 5.0, gap_s: float = 0.085, pause_s: float = 6.0) -> np.ndarray:
    ts = []
    cur = start_s
    for _ in range(n_codas):
        for k in range(clicks_per_coda):
            ts.append(cur + k * gap_s)
        cur += clicks_per_coda * gap_s + pause_s
    return np.asarray(ts, dtype=np.float64)


def test_1_genuine_maternal_social_coda() -> None:
    rng = np.random.default_rng(1)
    buf = rng.normal(0.0, 0.002, 50 * SR)
    emit = _coda_emits(6, 8, start_s=3.0, gap_s=0.085, pause_s=6.0)
    r = np.linspace(1200.0, 1320.0, len(emit))
    z = np.linspace(170.0, 180.0, len(emit))  # dt ~ 141-147 ms, distinct from 85 ms coda ICI
    _add_click_train(buf, emit, r, z, z_h=990.0, h_bot=10.0, ipi_ms=2.60, add_seabed=False)
    rows = pipeline.analyze_block(buf, SR, 990.0, 10.0, {"stratum": "A", "basin": "Pacific", "deployment": "syn", "iso_week": "2026-W01", "date_utc": "2026-01-01", "file_name": "syn1", "file_sha256": "abc"}, 0, "2026-01-01T00:00:00Z")
    social = [r for r in rows if r["track_class"] == "social"]
    assert social, f"Expected social coda track, got {rows}"
    tr = social[0]
    vals = [float(tr[f"{k}_ipi_ms"]) for k in ("d1", "d2", "e1", "e2")]
    qs = [float(tr[f"{k}_q"]) for k in ("d1", "d2", "e1", "e2")]
    assert min(qs) >= 2.0, f"Low q in genuine maternal coda: {qs}"
    assert max(vals) < 3.74 and (max(vals) - min(vals)) <= 0.15, f"4-half mismatch: {vals}"
    assert all(abs(v - 2.60) <= 0.10 for v in vals), f"Wrong IPI recovered: {vals}"
    assert float(tr["d1_p2_ratio"]) >= 2.0 and float(tr["e1_p2_ratio"]) >= 2.0, "Missing P2 harmonic"
    assert not score.echo_prefers_shifted(tr), "Genuine internal IPI falsely shift-flagged"
    print("PASS test_1_genuine_maternal_social_coda", vals, qs)


def test_2_stationary_seabed_bounce_rejected() -> None:
    rng = np.random.default_rng(2)
    buf = rng.normal(0.0, 0.002, 50 * SR)
    # Shallow grazing angle gives ~2.50 ms direct seabed bounce at h_bot=10 m, shifting by +(20/990)*dt on echo
    z_h, h_bot = 990.0, 10.0
    emit = _coda_emits(6, 8, start_s=3.0, gap_s=0.085, pause_s=6.0)
    # Choose r, z so direct seabed delay ~2.50 ms (sin theta = 2.50/13.33 = 0.1875 -> tan theta ~ 0.191) and dt ~ 140 ms (z ~ 370 m -> wait z/r small)
    # With z_h=990, h_bot=10, dt=140 ms -> z ~ 110..200 m -> let z=180 m, r=4300 m => H-z=810, sin=810/4375=0.185 => bot_dir=2.47 ms!
    r = np.full(len(emit), 4300.0)
    z = np.full(len(emit), 280.0)
    # Actually H-z=710 -> sin=0.163 -> 2.17 ms; H+z=1270 -> sin=0.283 -> 3.77 ms; wait use h_bot=15 or r=4300, z=480 -> H-z=510, sin=0.118 -> 2.36 at h_bot=15; or h_bot=10, z_h=990, z=190, r=4150 -> H-z=800 -> 2.53 ms, H+z=1180 -> 3.65 ms (shift=1.12 ms)!
    z = np.full(len(emit), 190.0)
    r = np.full(len(emit), 4150.0)
    _add_click_train(buf, emit, r, z, z_h=z_h, h_bot=h_bot, ipi_ms=None, add_seabed=True, seabed_amp=0.65)
    rows = pipeline.analyze_block(buf, SR, z_h, h_bot, {"stratum": "A", "basin": "Pacific", "deployment": "syn", "iso_week": "2026-W01", "date_utc": "2026-01-01", "file_name": "syn2", "file_sha256": "def"}, 0, "2026-01-01T00:00:00Z")
    assert rows, "Expected stationary seabed bounce track to be detected"
    tr = rows[0]
    vals = [float(tr[f"{k}_ipi_ms"]) for k in ("d1", "d2", "e1", "e2") if tr[f"{k}_ipi_ms"]]
    assert len(vals) < 4 or (max(vals) - min(vals)) > 0.15, f"Stationary seabed bounce bypassed 4-half gate: {tr}"
    assert score.echo_prefers_shifted(tr), f"Stationary seabed bounce was not shift-flagged: d1={tr['d1_ipi_ms']} e1={tr['e1_ipi_ms']} bs={tr['bot_shift_pred_ms']}"
    print("PASS test_2_stationary_seabed_bounce_rejected", tr["d1_ipi_ms"], tr["e1_ipi_ms"], "bs=", tr["bot_shift_pred_ms"])


def test_3_t3794_moving_bottom_line54_and_bound() -> None:
    # Exact PR #3794 Line 54 geometry (h_bot=20 m, z_h=1280 m, n=138, dur=112.62 s)
    z_h, h_bot, n, T = 1280.0, 20.0, 138, 112.62
    k = n // 4 + 1
    frac = np.clip((np.arange(n) - (k - 1)) / (n - 2 * k + 1), 0.0, 1.0)
    r = 3457.680388 + (3985.834962 - 3457.680388) * frac
    z = 91.234549 + (89.844764 - 91.234549) * frac
    d_path = np.hypot(r, z_h - z)
    e_path = np.hypot(r, z_h + z)
    emit = np.linspace(0.0, T - (d_path[-1] - d_path[0]) / C, n) + 2.0
    buf = np.zeros(int(math.ceil(emit[-1] + 2.0)) * SR, dtype=np.float64)
    _add_click_train(buf, emit, r, z, z_h=z_h, h_bot=h_bot, ipi_ms=None, add_seabed=True, seabed_amp=0.5)
    t_dir = emit + d_path / C
    t_echo = emit + e_path / C
    nh = n // 2
    d1, dq1, _, _, _ = pipeline.coherent_cepstrum(t_dir[:nh], buf, SR)
    d2, dq2, _, _, _ = pipeline.coherent_cepstrum(t_dir[nh:], buf, SR)
    e1, eq1, _, _, _ = pipeline.coherent_cepstrum(t_echo[:nh], buf, SR)
    e2, eq2, _, _, _ = pipeline.coherent_cepstrum(t_echo[nh:], buf, SR)
    # Reproduce PR #3794: 2-half D1-E2 falsely matches (~8.80 vs ~8.78), while 4-half diverges (~7.74, ~9.96)
    assert min(dq1, eq2) >= 2.0 and abs(d1 - e2) <= 0.15, f"Did not reproduce PR #3794 Line 54 2-half fake: d1={d1} e2={e2}"
    assert max(d1, d2, e1, e2) - min(d1, d2, e1, e2) > 1.0, f"4-half failed to reject Line 54: {(d1, d2, e1, e2)}"
    dt_ms = (e_path - d_path) / M_TO_MS
    row = {
        "z_h_m": str(z_h), "h_bot_m": str(h_bot), "dur_s": str(T),
        "dt_med_ms": f"{np.median(dt_ms):.2f}", "dt_drift_ms": f"{np.ptp(dt_ms):.2f}",
        "d1_ipi_ms": f"{d1:.3f}", "d1_q": f"{dq1:.3f}",
        "d2_ipi_ms": f"{d2:.3f}", "d2_q": f"{dq2:.3f}",
        "e1_ipi_ms": f"{e1:.3f}", "e1_q": f"{eq1:.3f}",
        "e2_ipi_ms": f"{e2:.3f}", "e2_q": f"{eq2:.3f}",
    }
    v_score = score.t3794_verdict(row, stress=False)
    v_check = check.check_t3794(row, None, False)
    assert v_score == v_check, f"T-3794 score/check mismatch: {v_score} vs {v_check}"
    # Verify a stationary bottom fake with matching fake lags IS excluded by both median & union_same_half
    fake_stat = {
        "z_h_m": "990.0", "h_bot_m": "10.0", "dur_s": "40.0",
        "dt_med_ms": "150.0", "dt_drift_ms": "1.0",
        "d1_ipi_ms": "2.600", "d1_q": "5.0", "d2_ipi_ms": "2.600", "d2_q": "5.0",
        "e1_ipi_ms": "2.600", "e1_q": "5.0", "e2_ipi_ms": "2.600", "e2_q": "5.0",
    }
    assert score.t3794_verdict(fake_stat)["union_same_half"] and check.check_t3794(fake_stat, None, False)["union_same_half"]
    # Also test a planted <3.74 ms moving-source seabed bounce at h_bot=10 m (social coda moving radially)
    emit_s = _coda_emits(6, 8, start_s=2.0, gap_s=0.085, pause_s=6.0)
    r_s = np.linspace(3800.0, 4250.0, len(emit_s))
    z_s = np.full(len(emit_s), 210.0)
    buf_s = np.zeros(int(math.ceil(emit_s[-1] + 5.0)) * SR, dtype=np.float64)
    _add_click_train(buf_s, emit_s, r_s, z_s, z_h=990.0, h_bot=10.0, ipi_ms=None, add_seabed=True, seabed_amp=0.55)
    td_s = emit_s + np.hypot(r_s, 990.0 - z_s) / C
    te_s = emit_s + np.hypot(r_s, 990.0 + z_s) / C
    nh_s = len(emit_s) // 2
    sd1, _, _, _, _ = pipeline.coherent_cepstrum(td_s[:nh_s], buf_s, SR)
    sd2, _, _, _, _ = pipeline.coherent_cepstrum(td_s[nh_s:], buf_s, SR)
    se1, _, _, _, _ = pipeline.coherent_cepstrum(te_s[:nh_s], buf_s, SR)
    se2, _, _, _, _ = pipeline.coherent_cepstrum(te_s[nh_s:], buf_s, SR)
    assert max(sd1, sd2, se1, se2) < 5.0 and (max(sd1, sd2, se1, se2) - min(sd1, sd2, se1, se2)) > 0.5, (sd1, sd2, se1, se2)
    print("PASS test_3_t3794_moving_bottom_line54_and_bound", f"d1={d1:.2f} d2={d2:.2f} e1={e1:.2f} e2={e2:.2f}", f"low=({sd1:.2f},{sd2:.2f},{se1:.2f},{se2:.2f})", v_score)


M_TO_MS = 1.5


def test_4_float64_spike_immunity() -> None:
    rng = np.random.default_rng(4)
    buf = rng.normal(0.0, 0.001, 220 * SR)
    buf[5 * SR] = 1.0e7  # catastrophic impulse that ruins float32 running sums
    pulse = _ricker()
    expected = [200.0 + k * 0.12 for k in range(6)]
    for tc in expected:
        _add_pulse(buf, tc, 0.05, pulse)
    t, snr = pipeline.detect_clicks(buf, SR)
    found = [tc for tc in expected if np.any(np.abs(t - tc) <= 0.005)]
    assert len(found) == len(expected), f"Spike corrupted detection: found {len(found)}/{len(expected)}"
    print("PASS test_4_float64_spike_immunity")


def test_5_harp_rest_split_and_fail_closed() -> None:
    raws = [(0.0, 75.0, 1000.0, 200000), (75.0, 150.0, 1195.0, 200000), (150.0, 225.0, 1270.0, 200000)]
    blocks = pipeline.split_harp_pieces(raws, 225.0)
    assert len(blocks) == 2, f"Expected 2 split blocks across 120 s rest, got {blocks}"
    assert abs(blocks[0][1] - 75.0) < 1e-6 and abs(blocks[1][0] - 75.0) < 1e-6 and abs(blocks[1][1] - 225.0) < 1e-6
    with tempfile.NamedTemporaryFile(suffix=".flac") as tf:
        tf.write(b"NOTFLAC")
        tf.flush()
        try:
            pipeline.parse_harp_blocks(pathlib.Path(tf.name))
            raise AssertionError("Expected parse_harp_blocks to fail closed")
        except ValueError:
            pass
    print("PASS test_5_harp_rest_split_and_fail_closed")


def test_6_t2994_two_whales_one_depth() -> None:
    rng = np.random.default_rng(6)
    buf = rng.normal(0.0, 0.001, 40 * SR)
    z_h, h_bot = 990.0, 10.0
    # Two whales at same depth (dt ~ 225 ms) with distinct IPIs 2.60 ms and 4.10 ms
    e_a = _coda_emits(1, 8, start_s=4.0, gap_s=0.095, pause_s=0.0)
    e_b = _coda_emits(1, 8, start_s=12.0, gap_s=0.095, pause_s=0.0)
    r_val, z_val = 2000.0, 240.0  # E-D ~ 170..225 ms -> pick exact z for 225 ms at r=2000: dt=225 -> ~210 ms? compute exact
    z_val = 225.0 * 1.5 * 0.5 * math.sqrt(1.0 + (2000.0 ** 2) / (z_h ** 2 - (225.0 * 1.5 / 2.0) ** 2))
    _add_click_train(buf, e_a, np.full(len(e_a), r_val), np.full(len(e_a), z_val), z_h, h_bot, 2.60, False)
    _add_click_train(buf, e_b, np.full(len(e_b), r_val), np.full(len(e_b), z_val), z_h, h_bot, 4.10, False)
    dt_s = (math.hypot(r_val, z_h + z_val) - math.hypot(r_val, z_h - z_val)) / C
    d_off = math.hypot(r_val, z_h - z_val) / C
    res = []
    for em in (e_a, e_b):
        td = em + d_off
        te = td + dt_s
        di, dq, _, _, _ = pipeline.coherent_cepstrum(td, buf, SR, min_cuts=5)
        ei, eq, _, _, _ = pipeline.coherent_cepstrum(te, buf, SR, min_cuts=5)
        assert min(dq, eq) >= 2.0 and abs(di - ei) <= 0.15, (di, dq, ei, eq)
        res.append(0.5 * (di + ei))
    assert abs(res[0] - res[1]) >= 0.30, f"Failed to separate two whales: {res}"
    print("PASS test_6_t2994_two_whales_one_depth", [round(x, 3) for x in res])


def test_7_isolation_edge_and_noise() -> None:
    all_c = np.array([1.0, 2.0, 2.012, 3.0, 4.0])
    iso = pipeline.filter_isolated_cuts(np.array([1.0, 2.0, 3.0, 4.0]), all_c, pipeline.CUT_POST_S)
    assert np.allclose(iso, [1.0, 3.0, 4.0]), f"Expected 2.0 dropped due to +12 ms neighbor, got {iso}"
    rng = np.random.default_rng(7)
    noise = rng.normal(0.0, 0.01, 20 * SR)
    _, nq, _, _, _ = pipeline.coherent_cepstrum(np.linspace(1.0, 15.0, 12), noise, SR)
    assert nq < 2.0, f"Noise exceeded q>=2.0: {nq}"
    # Burst-mask regression: HARP 11 ms burst must be masked while maternal coda + 10.9 ms seabed bounce survives
    sig = rng.normal(0.0, 0.001, 20 * SR)
    pulse = _ricker()
    for k in range(6):
        _add_pulse(sig, 3.0 + k * 0.012, 0.08, pulse)  # HARP disk burst
    coda_t = [10.0 + k * 0.085 for k in range(8)]
    for tc in coda_t:
        _add_pulse(sig, tc, 0.08, pulse)
        _add_pulse(sig, tc + 0.0109, 0.05, pulse)  # 10.9 ms overhead seabed bounce
    td, _ = pipeline.detect_clicks(sig, SR)
    assert not np.any((td >= 2.8) & (td <= 3.3)), f"HARP burst leaked through mask: {td}"
    kept = [tc for tc in coda_t if np.any(np.abs(td - tc) <= 0.004)]
    assert len(kept) == len(coda_t), f"Burst mask ate maternal coda clicks: {len(kept)}/{len(coda_t)}"
    print("PASS test_7_isolation_edge_and_noise")


def test_8_score_check_parity() -> None:
    base = {k: "" for k in pipeline.TRACK_FIELDS}
    rows = []
    # 1 matching <3.74 ms in W01, 1 mismatch in W02, 1 edge-pinned 2.20 ms (excluded), 1 noise FP
    r1 = {**base, "stratum": "A", "basin": "Pacific", "deployment": "d1", "iso_week": "2020-W01", "date_utc": "2020-01-02", "track_class": "social", "z_h_m": "990.0", "h_bot_m": "10.0", "dur_s": "40.0", "dt_med_ms": "150.0", "dt_drift_ms": "1.0", "bot_shift_pred_ms": "3.030", "d1_ipi_ms": "2.600", "d1_q": "4.0", "d1_p2_ratio": "3.0", "d2_ipi_ms": "2.620", "d2_q": "4.2", "d2_p2_ratio": "2.8", "e1_ipi_ms": "2.640", "e1_q": "3.9", "e1_p2_ratio": "2.5", "e1_shift_d1_q": "0.5", "e2_ipi_ms": "2.610", "e2_q": "3.8", "e2_p2_ratio": "2.7", "e2_shift_d2_q": "0.4", "noise_d1_ms": "5.000", "noise_d1_q": "2.5", "noise_d2_ms": "5.010", "noise_d2_q": "2.5", "noise_e1_ms": "5.020", "noise_e1_q": "2.5", "noise_e2_ms": "5.030", "noise_e2_q": "2.5"}
    r2 = {**r1, "deployment": "d2", "iso_week": "2020-W02", "date_utc": "2020-01-09", "d1_ipi_ms": "3.200", "d2_ipi_ms": "3.210", "e1_ipi_ms": "3.600", "e2_ipi_ms": "3.590"}
    r3 = {**r1, "iso_week": "2020-W03", "date_utc": "2020-01-16", "d1_ipi_ms": "2.200", "d2_ipi_ms": "2.200", "e1_ipi_ms": "2.200", "e2_ipi_ms": "2.200"}  # edge pinned
    rows.extend([r1, r2, r3])
    b_rows = [
        {"file_name": "f", "file_sha256": "s", "exchange_id": "ex1", "call_start_s": "10.0", "echo_ms_t2994": "225.0", "way_t2994": "level", "z_h_m": "990.0", "h_bot_m": "10.0", "bot_shift_pred_ms": "4.5", "n_dir_raw": "8", "n_dir_clean": "8", "n_echo_clean": "8", "dir_ipi_ms": "2.600", "dir_q": "3.5", "dir_p2_ratio": "2.5", "echo_ipi_ms": "2.620", "echo_q": "3.2", "echo_p2_ratio": "2.3", "echo_shift_q": "0.5", "dir_s9_ms": "", "dir_s9_q": "0.0", "echo_s9_ms": "", "echo_s9_q": "0.0", "error": ""},
        {"file_name": "f", "file_sha256": "s", "exchange_id": "ex1", "call_start_s": "25.0", "echo_ms_t2994": "225.0", "way_t2994": "level", "z_h_m": "990.0", "h_bot_m": "10.0", "bot_shift_pred_ms": "4.5", "n_dir_raw": "8", "n_dir_clean": "8", "n_echo_clean": "8", "dir_ipi_ms": "4.100", "dir_q": "3.8", "dir_p2_ratio": "3.0", "echo_ipi_ms": "4.120", "echo_q": "3.4", "echo_p2_ratio": "2.8", "echo_shift_q": "0.3", "dir_s9_ms": "", "dir_s9_q": "0.0", "echo_s9_ms": "", "echo_s9_q": "0.0", "error": ""},
    ]
    with tempfile.TemporaryDirectory() as td:
        tp = pathlib.Path(td) / "tracks.tsv"
        bp = pathlib.Path(td) / "bridge.tsv"
        pipeline.write_tsv(tp, pipeline.TRACK_FIELDS, rows)
        pipeline.write_tsv(bp, pipeline.BRIDGE_FIELDS, b_rows)
        res = score.score_files(tp, bp)
        assert res["stratum_a_social_low"]["n_clear_4h"] == 2
        assert res["stratum_a_social_low"]["n_match_4h"] == 1
        assert res["stratum_a_social_low"]["t3794_nom_union_excl"] == 1
        assert res["stratum_c_bridge"]["ex1"]["distinct_pairs_ge_030"] == 1
        mismatches = check.verify_against_summary(tp, bp, res)
        assert not mismatches, f"Parity mismatch: {mismatches}"
    print("PASS test_8_score_check_parity")


if __name__ == "__main__":
    test_1_genuine_maternal_social_coda()
    test_2_stationary_seabed_bounce_rejected()
    test_3_t3794_moving_bottom_line54_and_bound()
    test_4_float64_spike_immunity()
    test_5_harp_rest_split_and_fail_closed()
    test_6_t2994_two_whales_one_depth()
    test_7_isolation_edge_and_noise()
    test_8_score_check_parity()
    print("ALL 8 OFFLINE TESTS PASSED")
