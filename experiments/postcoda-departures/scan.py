#!/usr/bin/env python3
"""Stage A (100% blind to surface departures): Scan continuous 200 kHz HARP deployments for sperm
whale codas, expand +/- 60 min around each 6 h-separated encounter, and save call metadata +
coda waveforms ONLY. Never computes departure curves, echo tables, or surface outcomes.

Usage:
    python3 scan.py --out WORK --procs 12 [--deployments dep1,dep2] [--stop-encounters 90]
"""
import argparse, csv, datetime, hashlib, io, json, multiprocessing as mp, pathlib, time, urllib.request
import numpy as np
import core as C

S2854C_URL = "https://zenodo.org/api/records/10017459/files/SpermWhale_5minBin.csv/content"
S2854C_EXPECTED_SHA256 = None  # recorded on first fetch into recordings.csv
PROBE_BYTES = 1_250_000        # ~9 s at 200 kHz FLAC per probe (4 probes/file = ~36 s/file)
PROBE_FRACS = (0.0, 0.25, 0.50, 0.75)
STEP_S = 240.0
PAD_BEFORE, PAD_AFTER = 2.0, 7.0


def _worker_init():
    # Warm up numba once per spawned worker
    C.clicks(np.random.default_rng(0).normal(size=C.FS * 2).astype("f4") * 1e-3)


def _look_file(args):
    key, size = args
    hits = []
    try:
        p0, _, _, _, rate, dur, is_silent, pcs = C.head(key, size)
        if is_silent or rate != C.FS:
            return key, hits, ""
        for q in PROBE_FRACS:
            at = int(size * q)
            if at and size - at < PROBE_BYTES // 4:
                continue
            b = C.fetch(key, at, min(size, at + PROBE_BYTES))
            x, t0 = C.decode(b, key, at == 0, size)
            if len(x) < C.FS:
                continue
            z = C.clicks(x)
            for r in C.groups(z):
                if C.hint(r):
                    t_start = float(r["T"][0]) + t0
                    t_end = float(r["T"][-1]) + t0
                    if not C.crosses_rest(pcs, t_start, t_end):
                        hits.append(int(t_start // STEP_S))
        return key, sorted(set(hits)), ""
    except Exception as e:
        return key, hits, repr(e)[:200]


def _look_windows(args):
    """Probe specific time offsets (seconds) inside a file using PROBE_BYTES windows (for S2854C active 5-min bins)."""
    key, size, sec_offsets = args
    hits = []
    try:
        p0, _, _, _, rate, dur, is_silent, pcs = C.head(key, size)
        if is_silent or rate != C.FS:
            return key, hits, ""
        # Always include 4 uniform file-quarter probes plus exact active-bin offsets
        byte_starts = [int(size * q) for q in PROBE_FRACS if not (int(size * q) and size - int(size * q) < PROBE_BYTES // 4)]
        for s_off in sec_offsets:
            if 0.0 <= s_off < dur:
                at = C.place(key, size, s_off)
                byte_starts.append(0 if at <= p0 else at)
        # Deduplicate byte starts closer than PROBE_BYTES // 2
        byte_starts.sort()
        dedup = []
        for at in byte_starts:
            if not dedup or at - dedup[-1] >= PROBE_BYTES // 2:
                dedup.append(at)
        for at in dedup:
            b = C.fetch(key, at, min(size, at + PROBE_BYTES))
            x, t0 = C.decode(b, key, at == 0, size)
            if len(x) < C.FS:
                continue
            z = C.clicks(x)
            for r in C.groups(z):
                if C.hint(r):
                    t_start = float(r["T"][0]) + t0
                    t_end = float(r["T"][-1]) + t0
                    if not C.crosses_rest(pcs, t_start, t_end):
                        hits.append(int(t_start // STEP_S))
        return key, sorted(set(hits)), ""
    except Exception as e:
        return key, hits, repr(e)[:200]


def _read_tile(args):
    dep, key, size, tile, H, shape_dir = args
    b0 = tile * STEP_S
    try:
        _, _, _, _, rate, dur, is_silent, pcs = C.head(key, size)
        if is_silent or rate != C.FS:
            return key, tile, 0.0, 0, [], ""
        b1 = min(dur, b0 + STEP_S)
        if b1 - b0 < 1.0:
            return key, tile, 0.0, 0, [], ""
        x, t0 = C.sound(key, size, max(0.0, b0 - PAD_BEFORE), min(dur, b1 + PAD_AFTER))
        if len(x) < C.FS:
            return key, tile, 0.0, 0, [], ""
        z = C.clicks(x)
        R = [r for r in C.groups(z) if b0 <= float(r["T"][0]) + t0 < b1]
        n_hints = 0
        calls = []
        saved_ctx = False
        for r in R:
            ts0 = float(r["T"][0]) + t0
            ts1 = float(r["T"][-1]) + t0
            if C.crosses_rest(pcs, ts0, ts1):
                continue
            if C.hint(r):
                n_hints += 1
            kind = C.call_kind(r)
            if not kind:
                continue
            T_loc = r["T"]
            er = C.echo_readability(z, T_loc, r["s"], H, own_idx=r["idx"])
            utc_start = C.file_sec_to_utc(pcs, ts0)
            utc_mid = utc_start + float(r["g"].sum()) / 2e3
            st = C.stamp(key)
            call_id = f"{dep}:{st}@{ts0:.4f}"
            calls.append(dict(
                deployment=dep,
                file=st,
                key=key,
                start=round(ts0, 4),
                clock=round(utc_start, 3),
                clock_mid=round(utc_mid, 3),
                call=call_id,
                kind=kind,
                clicks=len(T_loc),
                gaps=" ".join(f"{float(g):.1f}" for g in r["g"]),
                first4=round(float(r["g"][:4].sum()), 1),
                level=round(float(r["s"]), 1),
                colour=round(float(r["colour"]), 1),
                clutter=er["clutter"],
                readable=er["readable"],
            ))
            # Save compact click context (+/- 3 s around call) + call shapes for blind call cards & voice!
            if shape_dir:
                sdir = pathlib.Path(shape_dir) / dep
                sdir.mkdir(parents=True, exist_ok=True)
                m_ctx = (z["t"] >= T_loc[0] - 3.0) & (z["t"] <= T_loc[-1] + 3.0)
                np.savez_compressed(
                    sdir / f"{st}_{ts0:.4f}.npz",
                    ctx_t=(z["t"][m_ctx] - T_loc[0]).astype("f4"),
                    ctx_s=z["s"][m_ctx].astype("f4"),
                    call_t=(T_loc - T_loc[0]).astype("f4"),
                    call_s=z["s"][r["idx"]].astype("f4"),
                    call_w=z["w"][r["idx"]],
                    call_k=z["k"][r["idx"]],
                )
        return key, tile, round(b1 - b0, 1), n_hints, calls, ""
    except Exception as e:
        return key, tile, -1.0, 0, [], repr(e)[:200]


def load_s2854c_active_bins(cache_path):
    """Fetch S2854C SpermWhale_5minBin.csv (CC0 1.0) and return sorted WAT_BP active UTC timestamps
    strictly after DEV Week 1 (2017-07-04T00:00:00Z .. 2018-06-14T00:00:00Z), plus file SHA-256."""
    cache_path = pathlib.Path(cache_path)
    if cache_path.exists():
        raw = cache_path.read_bytes()
    else:
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        raw = urllib.request.urlopen(S2854C_URL, timeout=60).read()
        cache_path.write_bytes(raw)
    sha = hashlib.sha256(raw).hexdigest()
    t0 = datetime.datetime(2017, 7, 4, 0, 0, 0, tzinfo=datetime.timezone.utc)
    t1 = datetime.datetime(2018, 6, 14, 0, 0, 0, tzinfo=datetime.timezone.utc)
    ts_list = []
    for r in csv.DictReader(io.StringIO(raw.decode("utf-8", "replace"))):
        dt = datetime.datetime.strptime(r["Bin"].strip(), "%d-%b-%Y %H:%M:%S").replace(tzinfo=datetime.timezone.utc)
        if t0 <= dt <= t1:
            v = r["WAT_BP"].strip()
            if v and v not in ("0", "0.0", "NaN", "NA"):
                if float(v) > 0:
                    ts_list.append(dt.timestamp())
    return sorted(ts_list), sha


def cluster_encounters(calls, gap_s=6 * 3600.0):
    """Cluster calls per deployment with >= 6 h silence boundary (identical to T-2994)."""
    by_dep = {}
    for c in calls:
        by_dep.setdefault(c["deployment"], []).append(c)
    encs = []
    eid = 0
    for dep, cs in sorted(by_dep.items()):
        cs.sort(key=lambda r: float(r["clock"]))
        cur = []
        for r in cs:
            if not cur or float(r["clock"]) - float(cur[-1]["clock"]) > gap_s:
                if cur:
                    eid += 1
                    encs.append((eid, dep, cur))
                cur = [r]
            else:
                cur.append(r)
        if cur:
            eid += 1
            encs.append((eid, dep, cur))
    return encs


def scan_deployment(row, out_dir, shape_dir, procs, s2854c_cache):
    dep = row["deployment"]
    H = float(row["hydrophone_depth_m"])
    mode = row["scan_mode"]
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    done_json = out_dir / f"{dep}.calls.json"
    if done_json.exists():
        d = json.loads(done_json.read_text())
        print(f"[SKIP cached] {dep}: {len(d['calls'])} calls, {d['n_encounters']} enc", flush=True)
        return d

    t_start = time.time()
    files = C.list_deployment_files(row["gcs_prefix"], deployment=dep)
    key_to_idx = {f[0]: i for i, f in enumerate(files)}
    print(f"\n=== Scanning {dep} ({row['ocean']} / {row['site']}, H={H:.0f}m, {len(files)} files, mode={mode}) ===", flush=True)

    todo = set()
    look_cache = out_dir / f"{dep}.look.json"
    extra_meta = {}

    if mode == "s2854c_active":
        # Map every S2854C active 5-min bin (+/- 30 min buffer) to overlapping files, then probe
        # uniformly (4 x 1.25 MB/file) + at each active bin center so we only decode full 4-min
        # tiles where coda hints actually occur!
        active_ts, sha = load_s2854c_active_bins(s2854c_cache)
        extra_meta["s2854c_sha256"] = sha
        extra_meta["s2854c_active_bins"] = len(active_ts)
        f_ts = np.array([f[3] for f in files], dtype=np.float64)
        cand_file_offsets = {}
        for u in active_ts:
            i0 = max(0, int(np.searchsorted(f_ts, u - 4200.0)) - 1)
            i1 = min(len(files), int(np.searchsorted(f_ts, u + 2100.0)) + 1)
            for i in range(i0, i1):
                if f_ts[i] <= u + 2100.0 and f_ts[i] + 2250.0 >= u - 1800.0:
                    offs = cand_file_offsets.setdefault(i, [])
                    for dt_bin in (60.0, 210.0):
                        rel = (u + dt_bin) - f_ts[i]
                        if 0.0 <= rel < 2240.0:
                            offs.append(rel)
        cand_file_idxs = set(cand_file_offsets.keys())
        cand_jobs = [(files[i][0], files[i][1], sorted(cand_file_offsets[i])) for i in sorted(cand_file_idxs)]
        print(f"  S2854C index ({len(active_ts)} active bins, sha256={sha[:12]}): {len(cand_jobs)}/{len(files)} candidate files to probe (incl. 2 probes/active 5-min bin)", flush=True)
        if look_cache.exists():
            L = json.loads(look_cache.read_text())
        else:
            L = {}
            with mp.Pool(procs, initializer=_worker_init) as pool:
                for n_done, (k, hits, err) in enumerate(pool.imap_unordered(_look_windows, cand_jobs, chunksize=2), 1):
                    L[k] = err if err else hits
                    if n_done % 100 == 0 or n_done == len(cand_jobs):
                        print(f"  {dep} s2854c look: {n_done}/{len(cand_jobs)} files ({time.time()-t_start:.0f}s)", flush=True)
            look_cache.write_text(json.dumps(L))
        for k, v in L.items():
            if isinstance(v, list) and k in key_to_idx:
                for tile in v:
                    todo.add((key_to_idx[k], int(tile)))
        # Negative coverage audit on 100 random S2854C-zero files (fixed seed 20261226)
        zero_audit_cache = out_dir / f"{dep}.zero_audit.json"
        if zero_audit_cache.exists():
            za = json.loads(zero_audit_cache.read_text())
        else:
            zero_idxs = sorted(set(range(len(files))) - cand_file_idxs)
            rng = np.random.default_rng(20261226)
            pick = sorted(rng.choice(zero_idxs, size=min(100, len(zero_idxs)), replace=False).tolist())
            za = {}
            with mp.Pool(procs, initializer=_worker_init) as pool:
                for k, hits, err in pool.imap_unordered(_look_file, [(files[i][0], files[i][1]) for i in pick], chunksize=2):
                    za[k] = err if err else hits
            zero_audit_cache.write_text(json.dumps(za))
        za_hints = sum(len(v) for v in za.values() if isinstance(v, list))
        extra_meta["s2854c_zero_audit_files"] = len(za)
        extra_meta["s2854c_zero_audit_hint_tiles"] = za_hints
        print(f"  {dep} s2854c look done: {len(todo)} seed tiles; zero-bin audit: {za_hints} hint tiles in {len(za)} random zero files ({time.time()-t_start:.0f}s)", flush=True)
    else:
        if look_cache.exists():
            L = json.loads(look_cache.read_text())
        else:
            L = {}
            half = out_dir / f"{dep}.look.half.json"
            if half.exists():
                L = json.loads(half.read_text())
            rem = [(f[0], f[1]) for f in files if f[0] not in L]
            with mp.Pool(procs, initializer=_worker_init) as pool:
                for n_done, (k, hits, err) in enumerate(pool.imap_unordered(_look_file, rem, chunksize=2), 1):
                    L[k] = err if err else hits
                    if n_done % 500 == 0 or n_done == len(rem):
                        print(f"  {dep} look: {len(L)}/{len(files)} files ({time.time()-t_start:.0f}s)", flush=True)
                        half.write_text(json.dumps(L))
            look_cache.write_text(json.dumps(L))
            half.unlink(missing_ok=True)
        for k, v in L.items():
            if isinstance(v, list) and k in key_to_idx:
                for tile in v:
                    todo.add((key_to_idx[k], int(tile)))
        print(f"  {dep} uniform look done: {len(todo)} seed tiles ({time.time()-t_start:.0f}s)", flush=True)

    # Pass 1: read seed tiles and expand to neighboring tiles while hints persist
    seen = {}
    calls = []
    errors = []
    with mp.Pool(procs, initializer=_worker_init) as pool:
        while todo:
            batch = [(dep, files[i][0], files[i][1], tile, H, shape_dir) for i, tile in sorted(todo)]
            more = set()
            for k, tile, sec, nh, cs, err in pool.imap_unordered(_read_tile, batch, chunksize=1):
                i = key_to_idx[k]
                seen[(i, tile)] = [sec, nh]
                if err:
                    errors.append([k, tile, err])
                    continue
                calls.extend(cs)
                if nh > 0:
                    if tile > 0:
                        more.add((i, tile - 1))
                    elif i > 0:
                        more.add((i - 1, 9))
                    if (tile + 1) * STEP_S < 2250.0:
                        more.add((i, tile + 1))
                    elif i + 1 < len(files):
                        more.add((i + 1, 0))
            todo = {x for x in more if x not in seen and 0 <= x[0] < len(files)}

        # Pass 2 (whole-encounter sweep): read every 4-min tile within +/- 60 min of every Pass-1 encounter
        if calls:
            encs1 = cluster_encounters(calls)
            f_ts = np.array([f[3] for f in files], dtype=np.float64)
            todo2 = set()
            for _, _, cs in encs1:
                u_min = min(float(c["clock"]) for c in cs) - 3600.0
                u_max = max(float(c["clock"]) for c in cs) + 3600.0
                i0 = max(0, int(np.searchsorted(f_ts, u_min - 2400.0)) - 1)
                i1 = min(len(files), int(np.searchsorted(f_ts, u_max + 300.0)) + 1)
                for i in range(i0, i1):
                    ov_a = max(0.0, u_min - f_ts[i])
                    ov_b = min(2250.0, u_max - f_ts[i])
                    if ov_b > ov_a:
                        for tile in range(int(ov_a // STEP_S), int(ov_b // STEP_S) + 1):
                            if (i, tile) not in seen:
                                todo2.add((i, tile))
            if todo2:
                print(f"  {dep} Pass-2 (+/-60m around {len(encs1)} enc): {len(todo2)} additional tiles", flush=True)
                batch2 = [(dep, files[i][0], files[i][1], tile, H, shape_dir) for i, tile in sorted(todo2)]
                for k, tile, sec, nh, cs, err in pool.imap_unordered(_read_tile, batch2, chunksize=1):
                    i = key_to_idx[k]
                    seen[(i, tile)] = [sec, nh]
                    if err:
                        errors.append([k, tile, err])
                    else:
                        calls.extend(cs)

    # Deduplicate calls by (file, start)
    uniq = {}
    for c in calls:
        uniq[(c["file"], c["start"])] = c
    calls = sorted(uniq.values(), key=lambda c: (c["clock"], c["start"]))
    encs = cluster_encounters(calls)
    readable_encs = [e for e in encs if any(c["readable"] == 1 for c in e[2])]

    # Record accessed files metadata (size + GCS ETag)
    used_file_idxs = sorted({i for i, _ in seen})
    file_records = [dict(deployment=dep, key=files[i][0], size=files[i][1], etag=files[i][2]) for i in used_file_idxs]

    res = dict(
        deployment=dep,
        ocean=row["ocean"],
        site=row["site"],
        collection=row["collection"],
        hydrophone_depth_m=H,
        total_files=len(files),
        tiles_read=len(seen),
        errors=len(errors),
        calls=calls,
        n_calls=len(calls),
        n_encounters=len(encs),
        n_readable_encounters=len(readable_encs),
        elapsed_s=round(time.time() - t_start, 1),
        file_records=file_records,
        **extra_meta,
    )
    done_json.write_text(json.dumps(res, indent=1))
    print(f"  [DONE] {dep}: {len(seen)} tiles read, {len(calls)} calls, {len(encs)} encounters ({len(readable_encs)} readable), {res['elapsed_s']}s", flush=True)
    return res


def aggregate(out_dir, results):
    out_dir = pathlib.Path(out_dir)
    all_calls = []
    effort_rows = []
    rec_rows = []
    for r in results:
        all_calls.extend(r["calls"])
        effort_rows.append(dict(
            deployment=r["deployment"], ocean=r["ocean"], site=r["site"], collection=r["collection"],
            hydrophone_depth_m=r["hydrophone_depth_m"], total_files=r["total_files"],
            tiles_read=r["tiles_read"], errors=r["errors"], n_calls=r["n_calls"],
            n_encounters=r["n_encounters"], n_readable_encounters=r["n_readable_encounters"],
            elapsed_s=r["elapsed_s"],
        ))
        rec_rows.extend(r.get("file_records", []))

    encs = cluster_encounters(all_calls)
    call_rows = []
    for eid, dep, cs in encs:
        for c in cs:
            row = dict(encounter=eid, **c)
            call_rows.append(row)

    if call_rows:
        with open(out_dir / "calls.csv", "w", newline="") as f:
            W = csv.DictWriter(f, list(call_rows[0].keys()), lineterminator="\n")
            W.writeheader(); W.writerows(call_rows)
    if effort_rows:
        with open(out_dir / "effort.csv", "w", newline="") as f:
            W = csv.DictWriter(f, list(effort_rows[0].keys()), lineterminator="\n")
            W.writeheader(); W.writerows(effort_rows)
    if rec_rows:
        with open(out_dir / "stageA_recordings.csv", "w", newline="") as f:
            W = csv.DictWriter(f, list(rec_rows[0].keys()), lineterminator="\n")
            W.writeheader(); W.writerows(rec_rows)

    tot_read = sum(r["n_readable_encounters"] for r in results)
    print(f"\n=== STAGE A AGGREGATE: {len(results)} deployments, {len(call_rows)} calls, {len(encs)} total encounters ({tot_read} readable) ===", flush=True)
    return tot_read


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--deployments-csv", default=str(pathlib.Path(__file__).with_name("deployments.csv")))
    ap.add_argument("--out", required=True)
    ap.add_argument("--shapes", required=True)
    ap.add_argument("--s2854c-cache", required=True)
    ap.add_argument("--procs", type=int, default=10)
    ap.add_argument("--only", default="", help="Optional comma-separated deployment subset")
    ap.add_argument("--stop-readable-encounters", type=int, default=90,
                    help="Blind sample-size stopping threshold (completed deployments only; 0 = run all)")
    ap.add_argument("--min-order-before-stop", type=int, default=7,
                    help="Always complete through at least this deployment order (7 = both Atlantic and Pacific) before blind stopping")
    args = ap.parse_args()

    rows = list(csv.DictReader(open(args.deployments_csv)))
    if args.only:
        want = set(args.only.split(","))
        rows = [r for r in rows if r["deployment"] in want]

    results = []
    cum_readable = 0
    for row in rows:
        res = scan_deployment(row, args.out, args.shapes, args.procs, args.s2854c_cache)
        results.append(res)
        cum_readable = aggregate(args.out, results)
        if args.stop_readable_encounters > 0 and cum_readable >= args.stop_readable_encounters and int(row["order"]) >= args.min_order_before_stop:
            print(f"\n[BLIND STOP] Reached {cum_readable} >= {args.stop_readable_encounters} readable encounters after completing {row['deployment']} (order {row['order']}). Stopping Stage A cleanly.", flush=True)
            break


if __name__ == "__main__":
    main()
