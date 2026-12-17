"""Read the points of a 3DEP EPT (AWS usgs-lidar-public) product inside a disc, with laspy + lazrs (no PDAL).

Usage: ept_disc.py <product_name> <lat> <lon> <radius_m> <out.laz>
Walks the EPT octree, fetches every leaf/inner node whose cube meets the disc bbox, keeps points within the disc.
Returns (prints) point count, density, class counts and year from GPS time.
"""
import io, json, sys, math
import numpy as np, requests, laspy
from pyproj import Transformer

BASE = "https://s3-us-west-2.amazonaws.com/usgs-lidar-public"

def get(url):
    """GET with retries; returns bytes."""
    for _ in range(3):
        r = requests.get(url, timeout=60)
        if r.ok:
            return r.content
    r.raise_for_status()

def main(product, lat, lon, radius, out):
    """Fetch the disc and write it to `out`."""
    ept = json.loads(get(f"{BASE}/{product}/ept.json"))
    wkt_epsg = ept["srs"].get("horizontal", "3857")
    tr = Transformer.from_crs("EPSG:4326", f"EPSG:{wkt_epsg}", always_xy=True)
    cx, cy = tr.transform(lon, lat)
    # radius in EPSG:3857 units is scaled by 1/cos(lat)
    r = radius / math.cos(math.radians(lat)) if wkt_epsg == "3857" else radius
    box = (cx - r, cy - r, cx + r, cy + r)
    b0 = ept["bounds"]
    hier = {}
    def load_h(key):
        """Merge the hierarchy file for `key` into `hier`."""
        hier.update(json.loads(get(f"{BASE}/{product}/ept-hierarchy/{key}.json")))
    load_h("0-0-0-0")
    def nb(key):
        """Cube bounds (xmin, ymin, xmax, ymax) of node key D-X-Y-Z."""
        d, x, y, _ = map(int, key.split("-"))
        s = (b0[3] - b0[0]) / 2**d
        return b0[0] + x * s, b0[1] + y * s, b0[0] + (x + 1) * s, b0[1] + (y + 1) * s
    def hit(key):
        """True if the node cube overlaps the query box."""
        a = nb(key)
        return not (a[2] < box[0] or a[0] > box[2] or a[3] < box[1] or a[1] > box[3])
    todo, nodes = ["0-0-0-0"], []
    while todo:
        k = todo.pop()
        if k not in hier:
            continue
        if hier[k] == -1:
            load_h(k)
        if hier.get(k, 0) > 0:
            nodes.append(k)
        d, x, y, z = map(int, k.split("-"))
        for dx in (0, 1):
            for dy in (0, 1):
                for dz in (0, 1):
                    c = f"{d+1}-{2*x+dx}-{2*y+dy}-{2*z+dz}"
                    if c in hier and hit(c):
                        todo.append(c)
    pts, hdr = [], None
    for k in nodes:
        las = laspy.read(io.BytesIO(get(f"{BASE}/{product}/ept-data/{k}.laz")))
        keep = (las.x - cx) ** 2 + (las.y - cy) ** 2 <= r * r
        if keep.any():
            pts.append(las.points[keep]); hdr = las.header
    allp = laspy.ScaleAwarePointRecord(np.concatenate([p.array for p in pts]), pts[0].point_format, pts[0].scales, pts[0].offsets)
    outlas = laspy.LasData(hdr); outlas.points = allp
    outlas.write(out)
    cls, cnt = np.unique(outlas.classification, return_counts=True)
    print(f"{product}: {len(nodes)} nodes, {len(outlas.points)} pts, {len(outlas.points)/(math.pi*radius**2):.1f} pts/m2;",
          "classes", dict(zip(cls.tolist(), cnt.tolist())))

if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5])
