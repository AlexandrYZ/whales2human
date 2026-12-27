"""Steady clicking from one direction, and whether it begins or ends beside a call. The rules of plan.md, used by tags.py and callers.py."""
import numpy as np

SPAN, LEAST = 15, 8                        # steady: a window of 15 s with 8 regular intervals or more
PACE, REGULAR = (0.3, 2.0), 0.25           # regular: within a quarter of the median of the eleven intervals around it, that median between 0.3 and 2 s
TIGHT, CONE = 3.0, 10.0                    # degrees: clicks of one whale lie so close together, and a whale so close to the direction of the call
REPEAT = 0.120                             # s: a click so soon after another one from the same direction repeats it
SOON, APART = 30, 2                        # s: a hunt begins if a steady window begins 2 to 30 s after the call
SILENT = SOON + SPAN                       # s: and none lies in the 45 s before the call or in the call
cosd = lambda x: np.cos(np.radians(x))


def unit(bearing, height):
    b, h = np.radians(bearing), np.radians(height)
    return np.stack([np.cos(h) * np.cos(b), np.cos(h) * np.sin(b), np.sin(h)], -1)


def regular(x):
    """Which intervals are regular. At the ends fewer than eleven are compared."""
    n = len(x)
    if not n: return np.zeros(0, bool)
    i, edge = np.arange(n), np.full(5, np.inf)
    w = np.sort(np.lib.stride_tricks.sliding_window_view(np.concatenate([edge, x, edge]), 11), 1)
    k = np.minimum(i, 5) + np.minimum(n - 1 - i, 5) + 1; m = (w[i, (k - 1) // 2] + w[i, k // 2]) / 2
    return (PACE[0] < m) & (m < PACE[1]) & (np.abs(x / m - 1) < REGULAR)


def steady(t, v, u, end):
    """For every whole second s: does a whale within 10 degrees of u click steadily from s to s + 15? A window lies inside the recording.
    Its clicks lie within 3 degrees of one direction. The densest one is tried first, then the densest one 6 degrees away from it, and so on."""
    near = v @ u > cosd(CONE + TIGHT); t, v = t[near], v[near]; out = np.zeros(max(int(end - SPAN) + 1, 0), bool)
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
    return out


def beside(flag, a, long):
    """Calls that begin at the seconds a and last so long. Five answers for each: is there room, silent before, and then a hunt begins, silent after, and a hunt had ended.
    The last two are the first two with time running backwards."""
    a = np.atleast_1d(np.asarray(a, float)); z = a + long; c = np.r_[0, np.cumsum(flag)]; top = len(flag)
    lo, hi = np.ceil(a - SILENT).astype(int), np.floor(z + SILENT - SPAN).astype(int); room = (a >= SILENT) & (z + SILENT <= top - 1 + SPAN)      # the last is the length of the recording in whole seconds
    some = lambda x, y: c[np.clip(y + 1, 0, top)] - c[np.clip(x, 0, top)] > 0                      # a steady window that begins from second x to second y
    before, after = some(lo, np.floor(z + APART - SPAN).astype(int)), some(np.ceil(z + APART).astype(int), hi)
    later, earlier = some(np.ceil(a - APART).astype(int), hi), some(lo, np.floor(a - APART - SPAN).astype(int))
    return np.stack([room, room & ~before, room & ~before & after, room & ~later, room & ~later & earlier], -1)
