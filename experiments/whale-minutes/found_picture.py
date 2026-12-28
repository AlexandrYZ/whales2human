"""found.csv as a picture, found.png, and three numbers that the plan did not ask for, found-after.txt: python3 found_picture.py > found-after.txt (needs matplotlib)"""

import csv

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

LEVELS = (6, 8, 10, 12, 14, 16, 18, 20)
rows, draw = list(csv.DictReader(open("found.csv"))), np.random.default_rng(1)


def share(kind, versions):
    by = {}
    for r in rows:
        if r["kind"] == kind and r["version"] in versions:
            by.setdefault((r["recorder"], r["recording"]), {}).setdefault(int(r["level"]), []).append(r["found"] == "yes")
    return np.array([[np.mean(v[level]) for level in LEVELS] for v in by.values()])


def half(v):
    i = np.flatnonzero(v >= 0.5)[0]
    return LEVELS[i - 1] + (LEVELS[i] - LEVELS[i - 1]) * (0.5 - v[i - 1]) / (v[i] - v[i - 1])


again = lambda v: v[draw.integers(len(v), size=len(v))].mean(0)
kinds = (("fast, a click every 0.5 s", "#1f6f8b", share("fast", ("all",))), ("slow by nature,\nother whales", "#888", share("slow", ("all",))), ("the same fast whales,\nevery second click silenced", "#c8553d", share("fast", ("half", "other half"))))
f, ax = plt.subplots(figsize=(8.4, 4.6), layout="constrained")
plt.rcParams |= {"font.size": 11}
for name, color, v in kinds:
    low, high = np.percentile([again(v) for _ in range(4000)], [2.5, 97.5], axis=0)
    ax.fill_between(LEVELS, 100 * low, 100 * high, color=color, alpha=0.18, lw=0)
    ax.plot(LEVELS, 100 * v.mean(0), color=color, lw=2.4, marker="o", ms=4)
ax.text(12.6, 90, "fast, a click\nevery 0.5 s", color="#1f6f8b", ha="right", va="center")
ax.text(16.3, 60, "the same whales, every\nsecond click silenced", color="#c8553d", va="top")
ax.text(14.2, 76, "slow by nature, other whales", color="#666", va="center")
ax.axvline(11.8, color="#bbb", lw=1, ls=":")
ax.text(11.7, 101, "a click is taken from here on", color="#777", ha="right", va="bottom", fontsize=9)
ax.set(xlabel="loudness of the whale's middle click, dB over the noise", ylabel="found, % of the whales", ylim=(-3, 108), xlim=(5.6, 21.4), xticks=LEVELS)
ax.spines[["top", "right"]].set_visible(False)
f.savefig("found.png", dpi=120)

fast, slow = kinds[0][2], kinds[1][2]
shift = [half(again(slow)) - half(again(fast)) for _ in range(4000)]
print(f"Slow by nature against fast, other whales at other places: half of them found at {half(slow.mean(0)):.1f} dB against {half(fast.mean(0)):.1f}, {half(slow.mean(0)) - half(fast.mean(0)):+.1f} dB ({np.percentile(shift, 2.5):+.1f} to {np.percentile(shift, 97.5):+.1f})")
found = [r for r in rows if r["found"] == "yes"]
print("What the column `loud` hides: the true level of the whales that were found, middle one and nine in ten")
for low, high in ((0, 16), (16, 18), (18, 20), (20, 22), (22, 99)):
    v = [int(r["level"]) for r in found if low < float(r["loud"]) <= high]
    print(f"   `loud` {low} to {high}: {len(v)} times, {np.median(v):.0f} dB ({np.percentile(v, 5):.0f} to {np.percentile(v, 95):.0f})")
large = [r for r in rows if r["pulses_before"] and float(r["pulses_before"]) >= 5]
print("Whales with pulses 5 ms or more apart: " + str(len({(r["recorder"], r["recording"]) for r in large if r["kind"] == "fast"})) + " fast, " + str(len({(r["recorder"], r["recording"]) for r in large if r["kind"] == "slow"})) + " slow. Found and with such pulses again:")
for level in LEVELS:
    ok = lambda k, ver: np.mean([r["found"] == "yes" and r["pulses"] != "" and float(r["pulses"]) >= 5 for r in large if r["kind"] == k and r["version"] in ver and int(r["level"]) == level])
    print(f"   {level:2d} dB: fast {ok('fast', ('all',)):.0%}, the same half as fast {ok('fast', ('half', 'other half')):.0%}, slow by nature {ok('slow', ('all',)):.0%}")
# A rough reckoning for #4256: whales lie evenly around the recorder and the sound falls by 20 dB for ten times the way, so 10 dB fainter whales are ten times as many
seen = lambda k, ver: sum(10 ** (-level / 10) * np.mean([r["found"] == "yes" and r["pulses"] != "" and float(r["pulses"]) >= 5 and float(r["loud"]) <= 18 for r in large if r["kind"] == k and r["version"] in ver and int(r["level"]) == level]) for level in LEVELS)
print("If whales lie evenly around and 10 dB fainter ones are ten times as many, then among large whales with `loud` up to 18:")
for name, k, ver in (("the same half as fast", "fast", ("half", "other half")), ("slow by nature", "slow", ("all",))):
    more = seen("fast", ("all",)) / seen(k, ver)
    print(f"   fast ones are found {more:.1f} times as often as those {name}. 76% fast in the table would be {0.76 / (0.76 + 0.24 * more):.0%} in the sea")
