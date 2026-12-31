"""Studies for prior_work_scan.py --plans and --prs: pages, plans and open pull requests, each study once.

Python 3.9+ standard library only. Reads local files, writes nothing, opens no connection, runs nothing it reads.
The scores are those of prior_work_scan.py. A study has the score of its best file.
"""
from __future__ import annotations

import json
import math
import posixpath
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import prior_work_scan as pws

PLAN = re.compile(r"(?:.+[-_])?plan(?:[-_]?\d+)?\.md", re.I)          # plan.md, PLAN.md, plan-2.md, order-plan.md
TAIL = re.compile(r"[-_]?plan(?:[-_]?\d+)?$", re.I)
LINK = re.compile(r"\]\(<?([^)\s#>]+)")
ID = re.compile(r"\bT-?(\d{2,5})\b")
OLD_HOURS = 24
FIELDS = {"number": int, "title": str, "url": str, "head": str, "files": list, "plans": list}


def plain(text: str) -> str:
    """One printable line. Titles in a snapshot were written by others."""
    return " ".join("".join(c if c.isprintable() else " " for c in str(text)).split())


def is_plan(path: str) -> bool:
    return path.startswith("experiments/") and PLAN.fullmatch(posixpath.basename(path)) is not None


def is_page(path: str) -> bool:
    folder, name = posixpath.split(path)
    return folder in pws.CORPUS_DIRS and name.endswith(".md") and name.lower() != "readme.md"


def links(path: str, text: str) -> list[str]:
    """Files of the repository that a text links to, in order."""
    out = []
    for target in LINK.findall(text):
        if "://" in target:
            hit = re.search(r"github\.com/[^/]+/[^/]+/(?:blob|tree)/[^/]+/(?:.*?/)??((?:experiments|theories|discoveries)/[^?]*)$", target)
            if hit:
                out.append(posixpath.normpath(hit.group(1)))
        else:
            out.append(posixpath.normpath(posixpath.join(posixpath.dirname(path), target)))
    return out


def own_id(path: str, text: str) -> str | None:
    """The ID a file gives itself: in its first heading, or at the start of one of its first lines."""
    for line in [s for s in text.splitlines() if s.strip()][:8]:
        hit = ID.search(line) if line.startswith("#") else re.match(r"[\s*·>\[]*T-?(\d{2,5})\b", line)
        if hit and (is_page(path) or line.startswith("#")):
            return f"T-{hit.group(1)}"
    return None


def home(plan: str, stems: dict[str, str], linked: dict[str, set[str]]) -> str | None:
    """The page a plan belongs to. Its name first, then the one page that links to it."""
    folder, name = posixpath.split(plan)
    stem = TAIL.sub("", name[:-3])
    by_link = linked.get(plan, set())
    if folder == "experiments":
        named = stems.get(stem)
    else:
        named = stems.get(posixpath.basename(folder))
        if stem:                                     # one of several plans in a folder: a page of its own goes first
            named = next((p for p in by_link if Path(p).stem == stem), None) or (None if len(by_link) == 1 else named)
    return named or (next(iter(by_link)) if len(by_link) == 1 else None)


def read_snapshot(path: Path) -> dict | None:
    """The snapshot, None if there is no such file. A damaged one stops the search."""
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        captured = datetime.fromisoformat(data["captured"].replace("Z", "+00:00"))
        if captured.tzinfo is None:
            raise ValueError("captured has no time zone")
        if not isinstance(data["repository"], str):
            raise ValueError("repository")
        for pr in data["pull_requests"]:
            for field, kind in FIELDS.items():
                if not isinstance(pr[field], kind):
                    raise ValueError(f"{field} of a pull request")
            if not all(isinstance(p["path"], str) and isinstance(p["text"], str) for p in pr["plans"]):
                raise ValueError(f"plans of pull request {pr['number']}")
    except (KeyError, TypeError, ValueError, AttributeError) as error:
        raise SystemExit(f"Error: {path} is not a snapshot made by pr_snapshot.py ({error!r}).")
    return dict(data, captured=captured.astimezone(timezone.utc))


def load(root: Path, plans: bool, snapshot: dict | None) -> tuple[list[tuple[str, str, str, str]], dict[str, dict]]:
    """Texts as (study, name shown, title, text), and the studies with their files."""
    texts, studies = [], defaultdict(lambda: {"files": [], "prs": [], "ids": []})
    pages = {p.relative_to(root).as_posix(): p.read_text(encoding="utf-8", errors="replace") for p in pws.iter_corpus_files(root)}
    stems = {}
    for path in pages:
        stems.setdefault(Path(path).stem, path)
    found = {}
    if plans or snapshot:
        found = {q: p for p in sorted((root / "experiments").rglob("*.md")) if is_plan(q := p.relative_to(root).as_posix())}
    linked = defaultdict(set)
    for path, text in pages.items():
        for target in links(path, text) if found else ():
            if target in found:
                linked[target].add(path)
    where = {path: path for path in pages}
    where.update({plan: home(plan, stems, linked) or plan for plan in found})
    for plan in found:                               # plan-2.md without a page stays with plan.md of its folder
        folder, name = posixpath.split(plan)
        if where[plan] == plan and folder != "experiments" and not TAIL.sub("", name[:-3]):
            where[plan] = where.get(f"{folder}/plan.md", plan)

    def add(study: str, shown: str, title: str, text: str) -> None:
        texts.append((study, shown, plain(title), text))

    for path, text in pages.items():
        studies[path]["files"].append(path)
        studies[path]["ids"].append(own_id(path, text))
        add(path, path, pws.extract_title(text, Path(path).stem), text)
    for plan, file in found.items() if plans else ():
        text = file.read_text(encoding="utf-8", errors="replace")
        studies[where[plan]]["files"].append(plan)
        studies[where[plan]]["ids"].append(own_id(plan, text))
        add(where[plan], plan, pws.extract_title(text, Path(plan).stem), text)
    for pr in snapshot["pull_requests"] if snapshot else ():
        touched = {where[f] for f in pr["files"] if f in where}
        study = touched.pop() if len(touched) == 1 else f"#{pr['number']}"
        label = f"#{pr['number']}"
        studies[study]["prs"].append(dict(number=pr["number"], url=plain(pr["url"]), head=plain(pr["head"])[:10], title=plain(pr["title"])))
        studies[study]["ids"] += [f"T-{n}" for n in ID.findall(pr["title"].split("]")[0])] if pr["title"].startswith("[") else []
        add(study, label, pr["title"], pr["title"])
        for plan in pr["plans"]:
            add(study, f"{label} {plain(plan['path'])}", pws.extract_title(plan["text"], pr["title"]), pr["title"] + "\n" + plan["text"])
    return texts, dict(studies)


def words(texts):
    """The texts as sets of words and of three words in a row, one after the other to save memory."""
    for study, shown, title, text in texts:
        toks = pws.tokenize(text)
        yield study, shown, title, set(toks), pws.shingles(toks, 3)


def rank(texts, query: str, short: bool, skip: str | None = None) -> list[dict]:
    """Studies by the score of their best text, as in prior_work_scan.query_prior_work.

    `texts` comes from words(). Study `skip` is left out."""
    q_toks = pws.tokenize(query)
    q_uni, q_sh3 = set(q_toks), pws.shingles(q_toks, 3)
    if not q_uni:
        return []
    df, rows = Counter(), []
    for study, shown, title, uni, sh3 in texts:
        if study == skip:
            continue
        df.update(q_uni & uni)
        rows.append((study, shown, title, q_uni & uni, len(uni), len(q_sh3 & sh3), len(sh3)))
    idf = {w: math.log((len(rows) + 1.0) / (df[w] + 1.0)) + 1.0 for w in q_uni}
    whole = sum(idf.values()) or 1.0
    best: dict[str, dict] = {}
    for study, shown, title, same, n_uni, n_same3, n_sh3 in rows:
        if short:
            j1 = sum(idf[w] for w in same) / whole
            j3 = n_same3 / len(q_sh3) if q_sh3 else 0.0
            score = 0.5 * j3 + 0.5 * j1
        else:
            j1 = len(same) / (len(q_uni) + n_uni - len(same))
            j3 = n_same3 / (len(q_sh3) + n_sh3 - n_same3) if n_same3 else 0.0
            score = 0.7 * j3 + 0.3 * j1
        hit = dict(study=study, shown=shown, title=title, score=round(score, 4), shingle3=round(j3, 4), token_score=round(j1, 4))
        if score > 0 and (study not in best or (-hit["score"], -hit["shingle3"]) < (-best[study]["score"], -best[study]["shingle3"])):
            best[study] = hit
    return sorted(best.values(), key=lambda r: (-r["score"], -r["shingle3"], r["study"]))


def report(root: Path, query_arg: str, top: int, plans: bool, prs: Path | None, now: datetime | None = None) -> list[str]:
    """The lines that prior_work_scan.py prints with --plans or --prs."""
    root = root.resolve()
    snapshot = read_snapshot(prs) if prs else None
    texts, studies = load(root, plans, snapshot)
    file = pws._safe_is_file(query_arg, root=root)
    query = file.read_text(encoding="utf-8", errors="replace") if file else query_arg
    skip = None
    if file and root in file.resolve().parents:
        own = file.resolve().relative_to(root).as_posix()
        skip = next((s for s, v in studies.items() if own in v["files"]), None)
    short = file is None and len(pws.tokenize(query)) < 30
    hits = rank(words(texts), query, short, skip)
    n_plans = sum(is_plan(f) for v in studies.values() for f in v["files"])
    n_pages = sum(is_page(f) for v in studies.values() for f in v["files"])
    out = [f"Searched: {n_pages} pages" + (f", {n_plans} plans" if plans else "") + "."]
    if not plans:
        out.append("Plans: not searched (--plans).")
    if prs is None:
        out.append("Open pull requests: NOT searched, no snapshot given (--prs FILE, made by tools/pr_snapshot.py).")
    elif snapshot is None:
        out.append(f"Open pull requests: NOT searched, {prs} does not exist.")
    else:
        hours = ((now or datetime.now(timezone.utc)) - snapshot["captured"]).total_seconds() / 3600
        shown = {h["study"] for h in hits[:top]}
        listed = sum(bool(studies[s]["prs"]) for s in shown)
        out.append(f"Open pull requests: {len(snapshot['pull_requests'])} of {plain(snapshot['repository'])} searched, "
                   f"snapshot of {snapshot['captured']:%Y-%m-%d %H:%M} UTC, {listed} of the studies below have one.")
        if hours > OLD_HOURS or hours < -1:
            out.append(f"  OLD SNAPSHOT: {hours:.0f} hours. Make a new one, others open pull requests every hour." if hours > 0
                       else "  The snapshot is from the future. Check the clock.")
    if skip:
        out.append(f"Left out as the study of the query itself: {skip}")
    out.append(f"Top {len(hits[:top])} closest prior studies ({pws.SHORT_MODE if short else pws.LONG_MODE}):")
    for h in hits[:top]:
        study = studies[h["study"]]
        out.append(f"  {h['score']:.4f} (3g={h['shingle3']:.4f}, tok={h['token_score']:.4f})  {h['shown']}  |  {h['title']}")
        others = [f for f in study["files"] if f != h["shown"]]
        if others:
            out.append("      same study: " + ", ".join(others[:4]) + (f" and {len(others) - 4} more" if len(others) > 4 else ""))
        for pr in study["prs"]:
            out.append(f"      open pull request #{pr['number']} at {pr['head']}: {pr['url']}")
        ids = sorted({i for i in study["ids"] if i})
        if len(ids) > 1:
            out.append("      its files give different IDs: " + ", ".join(ids))
    left = hits[top:]
    if hits[:top] and left and left[0]["score"] == hits[top - 1]["score"]:
        out.append(f"  (+{sum(h['score'] == hits[top - 1]['score'] for h in left)} more tied at {hits[top - 1]['score']:.4f})")
    if hits:
        out.append("Read the closest ones. Then write down what differs in your test (sample, rival, information, rule) and which result would change theirs.")
    return out
