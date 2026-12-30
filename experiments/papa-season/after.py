"""Looked at after the count: how much of the plain difference between summer and winter goes with the noise? python3 after.py > after.txt"""

import numpy as np

# isort: split
import season

KEYS = dict(columns={True: "summer", False: "winter"})


def main():
    q, _ = season.pieces(season.TEST)
    q = q[q.season != season.SHORT].reset_index(drop=True)
    q["warm"], q["c"] = q.season.isin(season.SUMMERS), np.floor(q.noise).astype(int)
    mark = q.mark.to_numpy()
    print("Pieces and marked pieces, % at each noise, all summers and all winters")
    t = q.assign(dB=q.c // 2 * 2).groupby(["deployment", "dB", "warm"]).mark.agg(["size", "mean"]).unstack().rename(**KEYS)
    t["mean"] = (100 * t["mean"]).round(1)
    print(t.to_string())

    print("\nThe same whales with the other noise: what a season would give with the noise of the other one, from its own share at each dB")
    for d, g in q.groupby("deployment"):
        curve = g.groupby(["warm", "c"]).mark.agg(["size", "mean"])
        for warm, name in ((True, "summer"), (False, "winter")):
            own = curve.loc[warm][lambda x: x["size"] >= 20]["mean"]
            other = g[g.warm != warm].c.clip(own.index.min(), own.index.max())
            print(f"{d}, {name}: {g[g.warm == warm].mark.mean():.1%} with its own noise, {np.interp(other, own.index, own).mean():.1%} with that of the other season, which had {g[g.warm != warm].mark.mean():.1%}")

    w = season.widening()
    held, plain = season.Count(q).run(mark)[0], season.Count(q.assign(noise=50.0)).run(mark)[0]
    print("\n" + season.text("noise not held, summer minus winter", (plain, plain * 0), w))
    print(season.text("noise held", (held, held * 0), w))
    part = 100 * (1 - held[:, 3] / plain[:, 3])
    low, high = np.percentile(part[0] + (part[1:] - part[0]) * w, [5, 95])
    print(f"So {part[0]:.0f}% of the plain difference goes with the noise ({low:.0f} to {high:.0f}%, the same draws of fortnights for both)")

    print("\nDays, as the older papers count them: a day with six files has at least one mark")
    six = q[q.groupby("day").begin.transform("nunique") == 6]
    print("all pieces of the day:", six.groupby(["warm", "day"]).mark.max().groupby("warm").agg(["size", "mean"]).round(3).rename(index=KEYS["columns"]).T.to_string().replace("\n", " | "))
    for low in (44, 48, 52):
        k = q[q.noise.between(low, low + 4, inclusive="left")]
        k = k[k.groupby("day").mark.transform("size") >= 4]
        s = k.groupby(["season", "day"]).mark.agg(lambda x: 1 - np.prod([(len(x) - x.sum() - i) / (len(x) - i) for i in range(4)]))  # a mark in four of these pieces, drawn at random
        s = s.groupby([s.index.get_level_values(0).str[:6]]).agg(["size", "mean"]).round(3)
        print(f"four pieces of {low} to {low + 4} dB from each day that has them:", s.T.to_string().replace("\n", " | "))

    print("\nThe rule of the thump set aside 30 pieces, 26 of them from 21 July to 20 August 2021, when airguns were heard. Without this rule:")
    keep, season.THUMP = season.THUMP, np.inf
    r, _ = season.pieces(season.TEST)
    season.THUMP = keep
    print(season.text("summer minus winter at equal noise", season.Count(r).run(r.mark.to_numpy()), w))

    print("\nThe middle noise of the season, dB:", q.groupby("season").noise.median().to_dict())
    k = q[q.mark == 1]
    print("Middle height of the clicks of a marked piece, dB over the noise and dB of counts as they arrive:", {KEYS["columns"][w]: (g["over"].median(), g["level"].median()) for w, g in k.groupby("warm")})


if __name__ == "__main__":
    main()
