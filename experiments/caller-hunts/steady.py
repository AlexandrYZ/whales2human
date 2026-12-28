"""Which rows get a forecast, steady clicking from one direction, whether it begins or ends beside a call, and how often it would elsewhere. The rules of plan.md, used by tags.py and callers.py."""
import numpy as np

SPAN, LEAST = 15, 6                        # steady: a window of 15 s with 6 regular intervals or more
PACE, REGULAR = (0.4, 2.0), 0.25           # regular: within a quarter of the median of the eleven intervals around it, that median between 0.4 and 2 s. The clicks of a coda come faster there
TIGHT, CONE = 3.0, 10.0                    # degrees: clicks of one whale lie so close together, and a whale so close to the direction of the call
REPEAT = 0.120                             # s: a click so soon after another one from the same direction repeats it
SOON, APART = 30, 3                        # s: a hunt begins if a steady window begins 3 to 30 s after the call. 3 s is as far as the search for rows looks ahead
SILENT = SOON + SPAN                       # s: and none lies in the 45 s before the call or in it, and no slow click comes from there in the 3 s after it
SLOW, KIN = PACE[0], 6.0                   # s, degrees: a click is slow if no other within 6 degrees of it comes 0.12 to 0.4 s before or after it. Those of a coda are not, and a copy of a click does not hide it
FIRST = False                              # True: slow clicks as the version of 28 December, 00:12 UTC, marked them. A line without a vote
BOUT = 60                                  # s: rows from one direction so close together are one call
cosd = lambda x: np.cos(np.radians(x)) + 1e-9    # a hair closer, so that exactly x degrees are outside for every program: the tables have directions to a tenth of a degree


def unit(bearing, height):
    b, h = np.radians(bearing), np.radians(height)
    return np.stack([np.cos(h) * np.cos(b), np.cos(h) * np.sin(b), np.sin(h)], -1)


def asked(rows):
    """rows of one recording: first click, last click, direction. Which get a forecast? In the order of their last clicks every row does, unless it begins less than 30 s after the end of a row
    from within 10 degrees that has one. Nothing that comes later plays a part. The second answer is the same with time running backwards, for the mirror image."""
    out = np.zeros((2, len(rows)), bool)
    for k, turned in enumerate((rows, [(-z, -a, u) for a, z, u in rows])):
        made = []
        for i in sorted(range(len(rows)), key=lambda i: (turned[i][1], i)):
            a, z, u = turned[i]
            if not any(a - y < SOON and u @ w > cosd(10.0) for y, w in made): made.append((z, u)); out[k, i] = True
    return out


def regular(x):
    """Which intervals are regular. At the ends fewer than eleven are compared."""
    n = len(x)
    if not n: return np.zeros(0, bool)
    i, edge = np.arange(n), np.full(5, np.inf)
    w = np.sort(np.lib.stride_tricks.sliding_window_view(np.concatenate([edge, x, edge]), 11), 1)
    k = np.minimum(i, 5) + np.minimum(n - 1 - i, 5) + 1; m = (w[i, (k - 1) // 2] + w[i, k // 2]) / 2
    return (PACE[0] < m) & (m < PACE[1]) & (np.abs(x / m - 1) < REGULAR)


def slow(t, v, u, first=False):
    """The times of all slow clicks within 10 degrees of u. first: no other of any kind within 0.4 s and 10 degrees of u."""
    if first: heard = t[v @ u > cosd(CONE)]; gap = np.diff(heard, prepend=-9.0, append=np.inf) > SLOW; return heard[gap[:-1] & gap[1:]]
    near = v @ u > cosd(CONE + KIN); t, v = t[near], v[near]; quick, k = np.zeros(len(t), bool), 1
    while k < len(t) and ((d := t[k:] - t[:-k]) <= SLOW).any(): two = (d > REPEAT) & (d <= SLOW) & ((v[k:] * v[:-k]).sum(1) > cosd(KIN)); quick[k:] |= two; quick[:-k] |= two; k += 1
    return t[~quick & (v @ u > cosd(CONE))]


def steady(t, v, u, end):
    """For every whole second s: does a whale within 10 degrees of u click steadily from s to s + 15? A window lies inside the recording.
    Its clicks lie within 3 degrees of one direction. The densest one is tried first, then the densest one 6 degrees away from it, and so on. The second answer is the times of all slow clicks within 10 degrees."""
    clicked, near = slow(t, v, u, FIRST), v @ u > cosd(CONE + TIGHT); t, v = t[near], v[near]; out = np.zeros(max(int(end - SPAN) + 1, 0), bool)
    for s in range(len(out)):
        i, j = np.searchsorted(t, (s, s + SPAN)); q, w = t[i:j], v[i:j]
        if j - i <= LEAST: continue
        like = w @ w.T > cosd(TIGHT); count, left = like.sum(1), np.ones(j - i, bool)
        while (n := np.where(left, count, 0)).max() > LEAST:
            k = int(n.argmax()); g = np.median(w[like[k]], 0); g /= np.linalg.norm(g)
            if g @ u > cosd(CONE):
                p = q[w @ g > cosd(TIGHT)]; p = p[np.diff(p, prepend=-9.0) > REPEAT]
                if regular(np.diff(p)).sum() >= LEAST: out[s] = True; break
            left &= w @ g <= cosd(2 * TIGHT); left[k] = False
    return out, clicked


def beside(clicking, a, long):
    """clicking: the two answers of `steady`. Calls that begin at the seconds a and last so long. Five answers for each: is there room, out of silence, and then a hunt begins, silent after, and a hunt had ended.
    The last two are the two before with time running backwards."""
    flag, t = clicking
    a = np.atleast_1d(np.asarray(a, float)).round(3); z = (a + long).round(3); c = np.r_[0, np.cumsum(flag)]; top = len(flag)
    lo, hi = np.ceil(a - SILENT).astype(int), np.floor(z + SILENT - SPAN).astype(int); room = (a >= SILENT) & (z + SILENT <= top - 1 + SPAN)      # the last is the length of the recording in whole seconds
    some = lambda x, y: c[np.clip(y + 1, 0, top)] - c[np.clip(x, 0, top)] > 0                      # a steady window that begins from second x to second y
    still = lambda x, y: np.searchsorted(t, x) == np.searchsorted(t, y)                             # no slow click from x to y
    before, after = some(lo, np.floor(z + APART - SPAN).astype(int)), some(np.ceil(z + APART).astype(int), hi)
    later, earlier = some(np.ceil(a - APART).astype(int), hi), some(lo, np.floor(a - APART - SPAN).astype(int))
    out, back = room & ~before & still(z, z + APART), room & ~later & still(a - APART, a); return np.stack([room, out, out & after, back, back & earlier], -1)


def moved(clicking, a, long, end):
    """The answers of `beside` for a call where it is, and moved by 1, 2, 3 ... whole seconds round the end of the recording."""
    return beside(clicking, np.r_[a, (a + np.arange(1, int(end))) % end], long)


def elsewhere(T, count, pulses, k):
    """T: calls x places x 5, the answers of `moved` for the calls of one recording. count: which of them are asked. k: 1 for hunts that begin, 3 for the mirror image.
    How many come out of silence, how many hunts begin beside them, and how many would at every place to which all of these calls can be moved together so that they still come out of silence.
    The same three once more for calls with the pulses of a sperm whale."""
    keep = count & T[:, 0, k]
    if not keep.any(): return None
    free, hunts, p = T[keep][:, :, k].all(0), T[keep][:, :, k + 1], pulses[keep]
    return keep.sum(), hunts[:, 0].sum(), hunts[:, free].sum(0), p.sum(), hunts[p, 0].sum(), hunts[p][:, free].sum(0)
