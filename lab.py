"""22 · Separating hypotheses with an interchange intervention"""
import json
import math
from itertools import product


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def add(a, b, scale=1.):
    return [x + scale*y for x, y in zip(a, b, strict=True)]


def lab22(rng):
    """Interchange a latent variable across all 16 ordered example pairs."""
    def encode(s, m):
        return [(s+m)/math.sqrt(2), (s-m)/math.sqrt(2)]
    axes = dict(seal=encode(1, 0), gap=encode(0, 1), first=[1, 0], same=[0, 0])
    records = list(product((0, 1), repeat=2))
    out = {}
    for name, r in axes.items():
        hits = flips = 0
        for b, a in product(records, repeat=2):
            h = encode(*b)
            z = add(h, r, dot(r, add(encode(*a), h, -1)))
            pred = int(math.sqrt(2)*z[0] > .5)
            target = a[0] or b[1]
            hits += pred == target
            flips += pred == target and target != max(b)
        out[name] = dict(hits_of_16=hits, flips_of_4=flips)
    return out


if __name__ == "__main__":
    result = lab22(None)
    print(json.dumps(result, indent=2, allow_nan=False))
