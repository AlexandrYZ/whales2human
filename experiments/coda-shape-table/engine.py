"""Scores for coda-shape-table: measures of one coda, rank correlation inside a date, what arithmetic alone gives, exact sign flips. Needs NumPy."""
import collections, math
import numpy as np

SHAPES = {   # name: (fewest gaps, function of an array [..., gaps, codas]). All of them stay the same if a coda is played faster as a whole
    "last gap / first gap": (3, lambda G: np.log(G[..., -1, :] / G[..., 0, :])),
    "edge gaps / inner gaps": (3, lambda G: np.log((G[..., 0, :] + G[..., -1, :]) / 2 / G[..., 1:-1, :].mean(-2))),
    "second half / first half": (4, lambda G: np.log(G[..., -(G.shape[-2] // 2):, :].mean(-2) / G[..., :G.shape[-2] // 2, :].mean(-2))),
    "share of first gap": (3, lambda G: G[..., 0, :] / G.sum(-2) * G.shape[-2]),
    "share of last gap": (3, lambda G: G[..., -1, :] / G.sum(-2) * G.shape[-2]),
    "last minus first share": (3, lambda G: (G[..., -1, :] - G[..., 0, :]) / G.sum(-2)),
    "unevenness": (2, lambda G: G.std(-2) / G.mean(-2)),                       # SD / mean, the CV of the PRs
    "unevenness of inner gaps": (4, lambda G: G[..., 1:-1, :].std(-2) / G[..., 1:-1, :].mean(-2)),
    "longest gap / shortest gap": (2, lambda G: np.log(G.max(-2) / G.min(-2))),
    "middle spread / median gap": (3, lambda G: (np.percentile(G, 75, -2) - np.percentile(G, 25, -2)) / np.median(G, -2)),
    "mean step": (3, lambda G: np.log(G[..., -1, :] / G[..., 0, :]) / (G.shape[-2] - 1)),
    "last gap / gap before": (3, lambda G: np.log(G[..., -1, :] / G[..., -2, :])),
}
SIZES = {"duration": lambda G: G.sum(-2), "mean gap": lambda G: G.mean(-2), "first gap": lambda G: G[..., 0, :], "last gap": lambda G: G[..., -1, :]}


def measure(name, G):
    """G: array [..., gaps, codas]. "gap 2", "gap 3 / gap 2", a name of SHAPES or SIZES"""
    if name in SIZES: return SIZES[name](G)
    if name in SHAPES: return SHAPES[name][1](G)
    if " / gap " in name: a, b = (int(x.split()[1]) for x in name.split(" / ")); return np.log(G[..., a - 1, :] / G[..., b - 1, :])
    return G[..., int(name.split()[1]) - 1, :]


def ranks(M):
    """Ranks along the last axis, equal values share the mean rank, minus the mean"""
    M = np.asarray(M, float); n = M.shape[-1]; o = np.argsort(M, -1, kind="stable"); s = np.take_along_axis(M, o, -1); at = np.broadcast_to(np.arange(n, dtype=float), M.shape)
    new = s[..., 1:] != s[..., :-1]
    if not new.all():
        first = np.concatenate([np.zeros((*M.shape[:-1], 1)), np.where(new, at[..., 1:], 0)], -1); last = np.concatenate([np.where(new, at[..., :-1], n - 1), np.full((*M.shape[:-1], 1), n - 1.0)], -1)
        at = (np.maximum.accumulate(first, -1) + np.minimum.accumulate(last[..., ::-1], -1)[..., ::-1]) / 2
    R = np.empty_like(M); np.put_along_axis(R, o, at, -1); return R - (n - 1) / 2


def rho(a, b):
    """Spearman along the last axis; nan where one side does not vary"""
    a, b = ranks(a), ranks(b); d = np.sqrt((a * a).sum(-1) * (b * b).sum(-1))
    with np.errstate(invalid="ignore", divide="ignore"): return np.where(d > 0, (a * b).sum(-1) / d, np.nan)


def shuffled(L, B, rng):
    """L [gaps, codas] -> [B, gaps, codas], every row of gaps in its own random order"""
    return np.take_along_axis(np.broadcast_to(L, (B, *L.shape)), rng.random((B, *L.shape)).argsort(-1), -1)


def common(L):
    """Variance that all gaps of the codas share: the mean covariance of the ln gaps, not below 0. L [gaps, codas]"""
    m = len(L); C = np.cov(L); return max(0.0, (C.sum() - np.trace(C)) / (m * (m - 1)))


def deal(G, B, rng, pace=True, share=None):
    """What arithmetic alone gives. G [gaps, codas] of one date (and one number of clicks). Returns [B, gaps, codas].
    Every gap position is dealt anew among the codas, so no gap knows of another. pace=True keeps one link: each coda is played faster or slower as a whole, as strongly as the
    gaps of the date move together (their mean covariance). share: take that strength as this part of the mean variance instead"""
    L = np.log(G); mu = L.mean(1, keepdims=True); Z = L - mu; Y = shuffled(Z, B, rng); n = Z.shape[1]
    if not pace or n < 3: return np.exp(mu + Y)
    v = Z.var(1, ddof=1); t2 = common(Z) if share is None else share * v.mean()
    keep = np.sqrt(np.clip(1 - t2 / np.maximum(v, 1e-12), 0, 1))[:, None]; T = Z.mean(0); sd = T.std(ddof=1)
    if t2 <= 0 or sd <= 0: return np.exp(mu + Y)
    T = shuffled(T[None], B, rng) * math.sqrt(t2) / sd
    return np.exp(mu + Y * keep + T)


def signflip(v):
    """Two-sided p of the mean of v when every value may as well have the other sign. Exact up to 13 values, then by the characteristic function on 2**13 steps"""
    v = np.asarray(v, float); n = len(v)
    if n == 0 or not np.any(v): return 1.0
    if n <= 13:
        s = np.zeros(1)
        for x in v: s = np.concatenate([s + x, s - x])
        return float((np.abs(s) >= abs(v.sum()) - 1e-12).mean())
    q = np.rint(v / np.abs(v).sum() * 2 ** 13); N = 2 ** 15; k = np.arange(N // 2 + 1); f = np.ones(len(k))
    for x in q: f *= np.cos(2 * np.pi * k * x / N)
    pmf = np.fft.irfft(f, N); o = int(abs(q.sum())); up = pmf[o:N // 2].sum()
    return float(min(1.0, max(2 * up if o else 1.0, 1e-14)))


def span(v):
    """Mean and 95% range over dates (Student)"""
    from statistics import NormalDist
    v = np.asarray(v, float); n = len(v); m = v.mean()
    if n < 2: return m, float("nan"), float("nan")
    h = tq(n - 1) * v.std(ddof=1) / math.sqrt(n); return m, m - h, m + h


def tq(d, _c={}):
    """97.5% point of Student's t with d degrees of freedom, by bisection on the integral"""
    if d not in _c:
        x = np.linspace(0, 200, 400001); y = (1 + x * x / d) ** (-(d + 1) / 2); c = np.cumsum((y[1:] + y[:-1]) / 2) * (x[1] - x[0]); half = math.sqrt(d * math.pi) * math.exp(math.lgamma(d / 2) - math.lgamma((d + 1) / 2)) / 2
        _c[d] = float(x[1:][np.searchsorted(c, 0.475 / 0.5 * half)])
    return _c[d]


def holm(p):
    """Adjusted p values"""
    p = np.asarray(p, float); o = np.argsort(p); n = len(p); a = np.maximum.accumulate(p[o] * (n - np.arange(n))); out = np.empty(n); out[o] = np.minimum(a, 1); return out


def beyond(d, slack=0.05):
    """p that the mean of d lies further than slack from 0"""
    d = np.asarray(d, float); m = d.mean(); return 1.0 if abs(m) <= slack else signflip(d - math.copysign(slack, m))


def deal_clicks(gaps, B, rng):
    """For the number of clicks with anything. gaps: list of ln gap arrays, one per coda, any length. Yields B lists: own number of clicks, a pace and deviations dealt over all codas of the date"""
    m = np.array([len(g) for g in gaps]); pace = np.array([g.mean() for g in gaps]); dev = np.concatenate([(g - g.mean()) * math.sqrt(len(g) / (len(g) - 1)) for g in gaps]); at = np.cumsum(m)[:-1]
    for _ in range(B):
        yield [p + e for p, e in zip(rng.permutation(pace), np.split(rng.permutation(dev), at))]
