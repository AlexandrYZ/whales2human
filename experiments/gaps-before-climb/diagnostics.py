"""T-3357. Account for the original scores. See diagnostics.md for the post-score plan."""
import argparse
import io
import sys
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from score import study, weights
from records import read
import numpy as np


def per_unit(labels):
    counts = Counter(labels)
    return np.array([1 / (len(counts) * counts[k]) for k in labels])


def report(results):
    f = results["nominal"][0]
    saved = f.losses[:, 2] - f.losses[:, 3]
    vs_shift = f.losses[:, 5] - f.losses[:, 3]
    terms = f.w * saved
    joint, ordinals = defaultdict(set), Counter()
    for r in f.rows:
        joint[r.b, r.a, r.b_start, r.a_start].add(r.sign)

    print("B ordinal A A-rising sign prior context step actual weight% switchable"
          " contribution_vs_context contribution_vs_rotation")
    labels = []
    for i, r in enumerate(f.rows):
        ordinals[r.b] += 1
        labels.append(f"{r.b} #{ordinals[r.b]}")
        if r.group == 7:
            switch = len(joint[r.b, r.a, r.b_start, r.a_start]) == 2
            print(labels[i], r.a, int(r.a_rising), f"{r.sign:+d} {r.prior:+.2f} {f.c[i]:+.2f}",
                  f"{f.c[i]+10*r.sign:+.2f} {f.y[i]:+.2f} {100*f.w[i]:.5f}", int(switch),
                  f"{terms[i]:+.5f} {f.w[i]*vs_shift[i]:+.5f}")
    print("maximum/median weight", f"{f.w.max()/np.median(f.w):.3f}")
    i = np.argmax(abs(terms))
    print("most influential vs context, all others at original weights",
          labels[i], f"{terms[i]:+.5f} {terms.sum()-terms[i]:+.5f}")
    for label, keep in [("block 7", f.g == 7), ("others", f.g != 7)]:
        print(label, "contributions vs context and rotation",
              f"{terms[keep].sum():+.5f} {f.w[keep] @ vs_shift[keep]:+.5f}")

    print("scoring unit, saving vs context (m^2)")
    outside = np.where(f.g != 7, f.w, 0)
    for label, w in [("planned", f.w), ("forecast", np.full(f.n, 1/f.n)),
                     ("B bout", per_unit([(r.b, r.b_start) for r in f.rows])),
                     ("block", per_unit(f.g)), ("omit 7 fixed", outside/outside.sum())]:
        print(label, f"{w @ saved:+.5f}")
    print("omit 7 refit", f"{20*f.drops[7]-100:+.5f}")

    print("sensitivity common weighted Z(original, change sign, change sign+context, full)")
    for name, (alt, _) in results.items():
        if alt is f:
            continue
        index = {r.key: j for j, r in enumerate(alt.rows)}
        i = [k for k, r in enumerate(f.rows) if r.key in index]
        j = [index[f.rows[k].key] for k in i]
        np.testing.assert_array_equal(f.y[i], alt.y[j])
        w = weights(f.g[i], f.s[i])
        z = [w @ (sign*(f.y[i]-context)) for sign, context in
             [(f.s[i], f.c[i]), (alt.s[j], f.c[i]), (alt.s[j], alt.c[j])]]
        print(name, len(i), int((w > 0).sum()), *(f"{v:+.5f}" for v in [*z, alt.z]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("D", type=Path)
    with redirect_stdout(io.StringIO()):
        days = read(parser.parse_args().D)
    report(study(days)[0])
