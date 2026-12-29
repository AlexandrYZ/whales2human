"""Slope quarter-delay audit. Distances in metres, output in samples."""
from math import dist, sqrt

scale = 9766 / 1500
drop = 4 / (3 * scale)
threshold = (2500 + drop**2) / (2 * drop)
print(f"One-sample threshold: {threshold:.6f} m")

for r in (1000, 5000, 10000, threshold):
    d = -2500 / (r + sqrt(r*r - 2500))
    bound = -0.75 * d * scale

    # Triangulate from the two endpoint ranges, then time each path.
    z = (100**2 + r*r - (r+d)**2) / 200
    source = (sqrt(r*r - z*z), 175 + z)
    a, b, c = [dist(source, (0, depth)) * scale for depth in (175, 200, 275)]
    residual = (3*a + c)/4 - b
    assert abs(residual - bound) < 1e-8
    assert abs(c - a - d*scale) < 1e-8
    if r == threshold:
        assert abs(residual - 1) < 1e-8
    print(f"{r:.6f} m: depth {source[1]:.6f}, max {bound:.6f}, replay {residual:.6f}")
