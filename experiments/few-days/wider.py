"""Run a program as it is, but with fairer bands from few redrawn units: wider.py K PROGRAM ARGUMENTS.

A band is often made by drawing the n days (tags, groups) again many times and taking the 2.5% and 97.5% points of the results. With few days
it is too narrow. K = 1 moves those two points outward to the shares of the expanded percentile interval (Hesterberg 2015, The American
Statistician 69, 371): the normal probability of -sqrt(n/(n-1)) t(n-1). K = 0 changes nothing. In both cases the file named by MENDED_LOG says
which n each band had and which inputs were opened.

How n is known: draws with replacement of n out of n are counted for each n. A list of B results fits n if n out of n was drawn B times, or a whole
multiple of B. If several n fit, the smallest one counts."""
import multiprocessing
import multiprocessing.context
import concurrent.futures
import os
import random
import runpy
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.stats import norm, t as student

K, PROGRAM = int(sys.argv[1]), sys.argv[2]
LOG = os.open(os.environ["MENDED_LOG"], os.O_WRONLY | os.O_APPEND | os.O_CREAT)
whole, single, used = Counter(), Counter(), [False]


def note(text):
    os.write(LOG, (text + " 1\n").encode())


def drawn(n, size):
    """Remember that `size` numbers were drawn with replacement from n units."""
    try:
        n = int(n)
        size = size if size is None or isinstance(size, tuple) else tuple(size) if hasattr(size, "__len__") else int(size)
    except (TypeError, ValueError):
        return
    if n < 2:
        return
    if used[0]:                                                    # a new round of draws after a band was taken
        whole.clear(), single.clear()
        used[0] = False
    if size is None:
        single[n] += 1
    elif isinstance(size, int):
        if size == n or n > 2 and size > n and size % n == 0:
            whole[n] += size // n
    elif n in size:
        whole[n] += int(np.prod(size)) // n


def units(length):
    """n of the list of results, or None."""
    for have in ({n: c for n, c in whole.items()}, {n: c / n for n, c in single.items()}):
        fit = sorted(n for n, c in have.items() if 1 <= (r := c / length) and (r < 1.12 or abs(r - round(r)) < 1e-9))
        if fit:
            return fit
    return []


def moved(p, n):
    """The share that takes the place of p."""
    if not (0 < p <= .1 or .9 <= p < 1):
        return p
    return float(norm.cdf((n / (n - 1)) ** .5 * student.ppf(p, n - 1)))


def quantile(real, scale):
    def f(a, q, axis=None, *args, **k):
        try:
            x = np.asarray(a)
            length = x.size if axis is None else x.shape[axis]
            p = np.asarray(q, float) / scale
            ends = bool(((p > 0) & (p <= .1) | (p >= .9) & (p < 1)).any())
        except (TypeError, ValueError, IndexError):
            return real(a, q, axis, *args, **k)
        if ends and length >= 100:
            fit = units(length)
            note(f"[band n={fit[0] if fit else 0}{' several' if len(fit) > 1 else ''}]")
            if fit:
                used[0] = True
                if K:
                    q = np.vectorize(lambda v: moved(v, fit[0]), otypes=[float])(p) * scale
                    q = float(q) if q.ndim == 0 else q
        return real(a, q, axis, *args, **k)
    return f


for name, scale in (("quantile", 1), ("percentile", 100), ("nanquantile", 1), ("nanpercentile", 100)):
    setattr(np, name, quantile(getattr(np, name), scale))

nr, Old, OldState, old_rng = np.random, np.random.Generator, np.random.RandomState, np.random.default_rng


def population(a):
    return a if np.ndim(a) == 0 else len(a)


class Generator(Old):
    def integers(self, low, high=None, size=None, dtype=np.int64, endpoint=False):
        if np.ndim(low) == 0 and np.ndim(high) == 0:
            drawn((low if high is None else high - low) + endpoint, size)
        return super().integers(low, high, size, dtype, endpoint)

    def choice(self, a, size=None, replace=True, p=None, axis=0, shuffle=True):
        if replace:
            drawn(population(a), size)
        return super().choice(a, size, replace, p, axis, shuffle)

    def multinomial(self, n, pvals, size=None):
        if np.ndim(n) == 0 and np.ndim(pvals) == 1 and n == len(pvals):
            drawn(n, (int(np.prod(size or 1)), int(n)))
        return super().multinomial(n, pvals, size)


class State(OldState):
    def randint(self, low, high=None, size=None, dtype=int):
        if np.ndim(low) == 0 and np.ndim(high) == 0:
            drawn(low if high is None else high - low, size)
        return super().randint(low, high, size, dtype)

    def choice(self, a, size=None, replace=True, p=None):
        if replace:
            drawn(population(a), size)
        return super().choice(a, size, replace, p)


def default_rng(seed=None):
    return seed if isinstance(seed, Old) else Generator(old_rng(seed).bit_generator)


main = State(nr.mtrand._rand._bit_generator)
nr.default_rng, nr.Generator, nr.RandomState, nr.randint, nr.choice = default_rng, Generator, State, main.randint, main.choice

old_choices, old_choice, old_range = random.Random.choices, random.Random.choice, random.Random.randrange


def choices(self, population, weights=None, *, cum_weights=None, k=1):
    drawn(len(population), k)
    return old_choices(self, population, weights, cum_weights=cum_weights, k=k)


def choice(self, seq):
    drawn(len(seq), None)
    return old_choice(self, seq)


def randrange(self, start, stop=None, step=1):
    drawn(start if stop is None else stop - start, None)
    return old_range(self, start, stop, step) if stop is not None else old_range(self, start)


random.Random.choices, random.Random.choice, random.Random.randrange = choices, choice, randrange
random.choices, random.choice, random.randrange = random._inst.choices, random._inst.choice, random._inst.randrange


def hook(event, args):
    if event == "open" and isinstance(args[0], (str, bytes, os.PathLike)):
        path = os.path.abspath(os.fsdecode(args[0]))
        if "/repo/" not in path and Path(path).suffix in (".csv", ".mat", ".txt", ".zip", ".npz", ".Rdata"):
            note(path)


os.cpu_count = multiprocessing.cpu_count = lambda: 2               # many programs run at a time, each may start two workers
pool, futures = multiprocessing.context.BaseContext.Pool, concurrent.futures.ProcessPoolExecutor.__init__
multiprocessing.context.BaseContext.Pool = lambda self, processes=None, *a, **k: pool(self, min(processes or 2, 2), *a, **k)
concurrent.futures.ProcessPoolExecutor.__init__ = lambda self, max_workers=None, *a, **k: futures(self, min(max_workers or 2, 2), *a, **k)
if "fork" in multiprocessing.get_all_start_methods():
    multiprocessing.set_start_method("fork")                       # the workers of a pool count and move as their parent does
    multiprocessing.Pool = multiprocessing.get_context("fork").Pool
sys.addaudithook(hook)
sys.argv = sys.argv[2:]
sys.path.insert(0, str(Path(PROGRAM).resolve().parent))
runpy.run_path(PROGRAM, run_name="__main__")
