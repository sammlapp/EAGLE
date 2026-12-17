"""Build the NOAA Digital Coast EPT registry: datasets/NOAA_digital_coast/noaa_dc_resources_AWS.geojson.

NOAA's Digital Coast lidar (topographic and topobathy; many state, USFS and BLM flights contributed by partners) is on
the public bucket s3://noaa-nos-coastal-lidar-pds, converted to NAVD88 / GEOID18: an EPT per dataset at
entwine/geoid18/<id>/ept.json and COPC tiles at laz/geoid18/<id>/. Unlike the 3DEP EPTs (always EPSG:3857), each NOAA
EPT keeps its own horizontal CRS (UTM, state plane, sometimes feet), which is stored here for eagle_als.fetch.

Footprints and acquisition dates come from the OpenTopography catalog API (federated NOAA records, id = NOAA dataset
id); the CRS, vertical unit and point count from each ept.json. Datasets without an ept.json are left out.
Columns: name (NOAA_DC_<id>; the product id used everywhere, like 3DEP folder names), noaa_id, title, url, copc_prefix,
storage_crs (horizontal EPSG), z_to_m (vertical unit -> metres), vert_crs, count, collect_start, collect_end,
collection_year (year of collect_start), topobathy (title mentions bathy), source = "noaa_dc".
Run: pixi run python src/streaming/noaa/fetch_noaa_metadata.py   (~2 min; network)
"""
import concurrent.futures as cf
import json
import re
import urllib.request
from pathlib import Path

import geopandas as gpd
import pandas as pd
from shapely.geometry import shape

OUT = Path(__file__).resolve().parents[3] / "datasets/NOAA_digital_coast/noaa_dc_resources_AWS.geojson"
BUCKET = "https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com"
OT = ("https://portal.opentopography.org/API/otCatalog?productFormat=PointCloud&minx=-180&miny=-15&maxx=180&maxy=72"
      "&detail=true&outputFormat=json&include_federated=true")


def get_json(url, timeout=120):
    """GET and parse JSON."""
    with urllib.request.urlopen(url, timeout=timeout) as r:
        return json.load(r)


def ept_info(noaa_id):
    """(horizontal EPSG, z_to_m, vertical CRS name, point count) from a NOAA ept.json; None if there is none."""
    from pyproj import CRS

    try:
        e = get_json(f"{BUCKET}/entwine/geoid18/{noaa_id}/ept.json", timeout=30)
    except Exception:
        return None
    srs = e.get("srs") or {}
    h = srs.get("horizontal")
    z_to_m, vname = None, None
    if srs.get("wkt"):
        crs = CRS.from_wkt(srs["wkt"])
        subs = crs.sub_crs_list or [crs]
        if not h:
            h = subs[0].to_epsg()
        v = [c for c in subs if c.is_vertical]
        if v:
            vname = v[0].name
            z_to_m = v[0].axis_info[0].unit_conversion_factor
        else:  # no vertical CRS: assume Z in the horizontal unit
            z_to_m = subs[0].axis_info[0].unit_conversion_factor
    return (f"EPSG:{h}" if h else None, z_to_m, vname, e.get("points"))


def main():
    """Query the catalog, read every ept.json, write the registry."""
    rows = []
    for d in get_json(OT, timeout=300)["Datasets"]:
        d = d["Dataset"]
        i = d["identifier"]["value"]
        if not re.fullmatch(r"\d+", i):  # NOAA records have numeric ids
            continue
        gj = d["spatialCoverage"]["geo"]["geojson"]
        geom = shape(gj["features"][0]["geometry"]) if gj.get("features") else shape(gj)
        dates = re.findall(r"\d{4}-\d{2}-\d{2}", str(d.get("temporalCoverage", "")))
        rows.append(dict(noaa_id=int(i), title=d["name"], collect_start=dates[0] if dates else None,
                         collect_end=dates[-1] if dates else None, geometry=geom))
    g = gpd.GeoDataFrame(rows, crs=4326).drop_duplicates("noaa_id")
    with cf.ThreadPoolExecutor(32) as ex:
        info = list(ex.map(ept_info, g.noaa_id))
    g["storage_crs"], g["z_to_m"], g["vert_crs"], g["count"] = zip(*[r or (None,) * 4 for r in info])
    n_all = len(g)
    g = g[g.storage_crs.notna()].copy()
    g["name"] = "NOAA_DC_" + g.noaa_id.astype(str)
    g["url"] = BUCKET + "/entwine/geoid18/" + g.noaa_id.astype(str) + "/ept.json"
    g["copc_prefix"] = BUCKET + "/laz/geoid18/" + g.noaa_id.astype(str) + "/"
    g["collection_year"] = pd.to_datetime(g.collect_start, errors="coerce").dt.year
    g["topobathy"] = g.title.str.contains("bathy", case=False)
    g["source"] = "noaa_dc"
    g["geometry"] = g.geometry.simplify(1e-4)  # ~10 m; keeps the file small
    cols = ["name", "noaa_id", "title", "url", "copc_prefix", "storage_crs", "z_to_m", "vert_crs", "count",
            "collect_start", "collect_end", "collection_year", "topobathy", "source", "geometry"]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    g[cols].sort_values("noaa_id").to_file(OUT, driver="GeoJSON")
    print(f"{len(g)} of {n_all} NOAA datasets have an EPT -> {OUT}")
    print("z_to_m:", g.z_to_m.round(4).value_counts(dropna=False).to_dict())
    print("storage CRS (top):", g.storage_crs.value_counts().head(8).to_dict())
    print("no collection year:", int(g.collection_year.isna().sum()), "| topobathy:", int(g.topobathy.sum()))


if __name__ == "__main__":
    main()
