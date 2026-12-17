"""Match NEON terrestrial sites to USGS 3DEP (AWS EPT) products and to NEON AOP lidar years.

Inputs: neonutilities' bundled site metadata, the repo's 3DEP AWS footprint table, NEON CHM availability JSON.
Output: one row per (site, 3DEP product) touching a 5x5 grid within +-2 km of the tower, with share of grid covered,
plus a per-site summary. Tower coordinates stand in for plot locations (TOS plot centroids not fetched here).
"""
import json, sys
from pathlib import Path
import neonutilities
import numpy as np, pandas as pd, geopandas as gpd
from shapely.geometry import Point
from pyproj import Transformer

repo, meta_dir = sys.argv[1], sys.argv[2]
sites = pd.read_csv(next((Path(neonutilities.__file__).parent / "__resources__").glob("neon_field_site_metadata_*.csv")))
sites = sites[sites.field_site_type.str.contains("Terrestrial")].copy()
fp = gpd.read_file(f"{repo}/datasets/USGS_3dep/usgs_3dep_resources_AWS.geojson")
aop = json.load(open(f"{meta_dir}/aop_DP3.30015_chm_availability.json"))
rows = []
for s in sites.itertuples():
    zone = int(str(s.field_utm_zone)[:-1])
    to_ll = Transformer.from_crs(f"EPSG:326{zone:02d}", "EPSG:4326", always_xy=True)
    offs = np.linspace(-2000, 2000, 5)
    pts = [Point(*to_ll.transform(s.field_utm_easting + dx, s.field_utm_northing + dy)) for dx in offs for dy in offs]
    tower = Point(s.field_longitude, s.field_latitude)
    cand = fp[fp.intersects(gpd.GeoSeries(pts).unary_union.convex_hull)]
    for p in cand.itertuples():
        share = np.mean([p.geometry.contains(q) for q in pts])
        rows.append(dict(site=s.field_site_id, product=p.name, collection_year=p.collection_year, ql=p.ql,
                         leaf_on=p.leaf_on, covers_tower=p.geometry.contains(tower), grid_share=share))
m = pd.DataFrame(rows)
m.to_csv(f"{meta_dir}/neon_site_3dep_products.csv", index=False)
summ = []
for s in sites.itertuples():
    sub = m[(m.site == s.field_site_id) & (m.grid_share > 0)] if len(m) else m
    yrs = sorted({int(y) for y in sub.collection_year.dropna()})
    aop_years = sorted({int(x[:4]) for x in aop.get(s.field_site_id, [])})
    gaps = [min(abs(a - y) for y in yrs) for a in aop_years] if yrs else []
    summ.append(dict(site=s.field_site_id, domain=s.field_domain_id, state=s.field_site_state,
                     type=s.field_site_type, nlcd=s.field_dominant_nlcd_classes,
                     n_3dep=len(sub), dep_years=",".join(map(str, yrs)),
                     best_grid_share=round(sub.grid_share.max(), 2) if len(sub) else 0,
                     aop_years=",".join(map(str, aop_years)),
                     min_gap_aop_vs_3dep=min(gaps) if gaps else None,
                     n_aop_years_within3=sum(g <= 3 for g in gaps)))
S = pd.DataFrame(summ).sort_values(["domain", "site"])
S.to_csv(f"{meta_dir}/neon_site_3dep_summary.csv", index=False)
pd.set_option("display.width", 250, "display.max_colwidth", 40, "display.max_rows", 200)
print(S.drop(columns=["nlcd", "type"]).to_string(index=False))
