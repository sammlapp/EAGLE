"""Plot footprints: the shape, size and orientation of the area a label describes, as one short string.

    r11.3        disc of radius 11.3 m
    s20          square of side 20 m (the full side), edges along the UTM grid axes of the cookie
    s30a-8.9     the same for a 30 m square turned by -8.9 degrees (counter-clockwise from UTM grid east)

Every row of a benchmark task has one (`Task.df["footprint"]`, from datasets/registry.yaml through
`registry.row_footprints`), and lidar crops, NAIP pooling, feature directories and result labels all derive from it, so a
square and a disc with the same number can never be mixed up. Feature directories are named by `folder` (no angle: s30/);
the shards store the full string per row. Sizes are rounded to 0.1 m and angles to 0.1 degree, because they are keys.
"""

import re

import numpy as np

DECIMALS = 1
COOKIE_RADIUS = 100.0  # m, radius of the cached cookies
_KEY = re.compile(r"([rs])(\d+(?:\.\d+)?)(?:a(-?\d+(?:\.\d+)?))?")


def make(shape, size, rotation=0.0):
    """Footprint string of a "circle" (size = radius, m) or "square" (size = full side, m; rotation in degrees). A square
    looks the same after a quarter turn, so its angle is reduced to [-45, 45)."""
    size = round(float(size), DECIMALS)
    if shape == "circle":
        return f"r{size:g}"
    if shape != "square":
        raise ValueError(f"shape must be circle or square, got {shape!r}")
    angle = round((float(rotation) + 45) % 90 - 45, DECIMALS)
    return f"s{size:g}" + (f"a{angle:g}" if angle else "")


def parse(key):
    """(shape, size, rotation) of a footprint string."""
    m = _KEY.fullmatch(key)
    if m is None or (m[1] == "r" and m[3]):
        raise ValueError(f"not a footprint: {key!r} (expected e.g. r11.3, s20, s30a-8.9)")
    return {"r": "circle", "s": "square"}[m[1]], float(m[2]), float(m[3] or 0)


def folder(key):
    """Feature directory name of a footprint: the string without its angle."""
    return key.split("a")[0]


def inside(x, y, key):
    """Bool array: the offsets (x east, y north, m from the plot centre) that lie in the footprint (edges included)."""
    shape, size, rotation = parse(key)
    x, y = np.asarray(x, float), np.asarray(y, float)
    if shape == "circle":
        return x**2 + y**2 <= size**2 + 1e-6
    c, s = np.cos(np.radians(rotation)), np.sin(np.radians(rotation))
    half = size / 2 + 1e-6
    return (np.abs(c * x + s * y) <= half) & (np.abs(c * y - s * x) <= half)


def area(key):
    """Area of the footprint (m2)."""
    shape, size, _ = parse(key)
    return np.pi * size**2 if shape == "circle" else size**2


def reach(key):
    """Distance (m) from the centre to the farthest point of the footprint: the radius, or half a square's diagonal."""
    shape, size, _ = parse(key)
    return size if shape == "circle" else size / np.sqrt(2)


def cap(key, radius=COOKIE_RADIUS):
    """The footprint, shrunk if needed so that it fits in a cookie of `radius` m (discs to r100, squares to s141.4)."""
    shape, size, rotation = parse(key)
    limit = radius if shape == "circle" else np.floor(radius * np.sqrt(2) * 10) / 10
    return key if size <= limit else make(shape, limit, rotation)


def label(keys, text=False):
    """Footprints of many rows in short: "r30", "r11.3-17.9", "s20"; with `text`, "11.3-17.9 m disc", "20 m square"."""
    out = []
    sizes = {}
    for k in set(keys):
        shape, size, _ = parse(k)
        sizes.setdefault(shape, set()).add(size)
    for shape in sorted(sizes):
        lo, hi = min(sizes[shape]), max(sizes[shape])
        span = f"{lo:g}" if lo == hi else f"{lo:g}-{hi:g}"
        out.append(f"{span} m {'disc' if shape == 'circle' else 'square'}" if text else f"{shape[0].replace('c', 'r')}{span}")
    return " + ".join(out) if text else "+".join(out)


def grid_rotation(lat, lon, crs, step=15.0):
    """Angle (degrees, counter-clockwise from UTM grid east, in [-45, 45)) of the x axis of `crs` at each point, in the
    UTM zone its cookie uses. For labels on another grid, e.g. NLCD's Albers pixels."""
    from pyproj import Transformer

    from .fetch import utm_epsg

    lat, lon = np.asarray(lat, float), np.asarray(lon, float)
    x, y = Transformer.from_crs("EPSG:4326", crs, always_xy=True).transform(lon, lat)
    zone, out = np.array([utm_epsg(a, b) for a, b in zip(lon, lat)]), np.empty(len(lat))
    for z in np.unique(zone):
        i = zone == z
        tr = Transformer.from_crs(crs, f"EPSG:{z}", always_xy=True)
        (x0, y0), (x1, y1) = tr.transform(x[i] - step, y[i]), tr.transform(x[i] + step, y[i])
        out[i] = np.degrees(np.arctan2(y1 - y0, x1 - x0))
    return (out + 45) % 90 - 45
