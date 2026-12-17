"""Public lidar for the PNW CMS plots beyond the AWS 3DEP EPT index: which source, which flight, how it is served.

Since 2026-12-17 02_match_lidar.py pairs plots with 3DEP and NOAA EPTs (sources 1-2, streamable); plots whose only
lidar within the gap is plain LAZ (3-4) are dropped from the task and listed in catalog/dropped_laz_only_plots.csv.

Sources, in order of preference (the first with a flight within --max-gap years of the inventory wins):
  1. USGS 3DEP on AWS (EPT, usgs-lidar-public): 02_match_lidar.py's pairing, rows with lidar_source usgs_3dep
  2. NOAA Digital Coast (EPT + COPC tiles on s3://noaa-nos-coastal-lidar-pds): 02's rows with lidar_source noaa_dc,
     plus other NOAA flights found through the OpenTopography catalog API (federated datasets with numeric ids)
  3. USGS LPC projects that are not on AWS EPT (WESM work units; plain LAZ tiles on rockyweb, tile footprints in the
     project's .vpc file)
  4. OpenTopography-hosted datasets (OTLAS ids; plain LAZ tiles + tile index on opentopography.s3.sdsc.edu/pc-bulk)
Not queried (no machine-readable index found): Washington DNR lidar portal (whole-project ZIP downloads), DOGAMI
(Oregon; 18 km tile ZIPs; its project footprints are in catalog/dogami_projects_by_plot.csv), Idaho Lidar Consortium
(ArcGIS web map; point clouds on request).

Inputs: derived/plots_metric.parquet (01), derived/plots_matched.parquet (02), WESM.gpkg (USGS work-unit footprints,
3.9 GB, https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/metadata/WESM.gpkg; --wesm), network access for the
OpenTopography catalog and the DOGAMI project layer.
Outputs: catalog/lidar_sources_by_plot.csv (every candidate flight within the gap), catalog/lidar_best_source.csv (one
row per plot), catalog/lidar_sources_by_project.csv, catalog/dogami_projects_by_plot.csv,
catalog/dropped_laz_only_plots.csv (plots with lidar within the gap only as plain LAZ tiles: not in the task).
"""
import argparse
import json
import urllib.request
from pathlib import Path
import geopandas as gpd
import numpy as np
import pandas as pd
from shapely.geometry import shape

RAW = Path("datasets/raw/PNW_CMS/derived")
CAT = Path("data_cleaning/pnw_cms/catalog")
BBOX = (-124.6, 42.0, -114.9, 49.1)
OT_URL = ("https://portal.opentopography.org/API/otCatalog?productFormat=PointCloud&minx={}&miny={}&maxx={}&maxy={}"
          "&detail=true&outputFormat=json&include_federated=true")
DOGAMI_URL = ("https://gis.dogami.oregon.gov/arcgis/rest/services/lidar/DOGAMI_Lidar_Project_Status/MapServer/1/query"
              "?where=1%3D1&outFields=Project,Year,Program,Pulse_Dens&outSR=4326&f=geojson")
SOURCES = {1: "USGS 3DEP AWS EPT", 2: "NOAA Digital Coast EPT+COPC", 3: "USGS LPC LAZ tiles (not on AWS)",
           4: "OpenTopography LAZ tiles"}


def get_json(url):
    """GET a URL and parse the JSON body."""
    with urllib.request.urlopen(url, timeout=120) as r:
        return json.load(r)


def plots_gdf():
    """Plot table (01) as a GeoDataFrame in EPSG:4326."""
    p = pd.read_parquet(RAW / "plots_metric.parquet")
    return gpd.GeoDataFrame(p, geometry=gpd.points_from_xy(p.lon, p.lat), crs=4326)


def opentopography(g):
    """Plots x OpenTopography catalog datasets (own and federated NOAA; federated USGS 3DEP left out, as 1 covers it).
    Returns plot_id, product, product_id, cyear, source_rank."""
    rows = []
    for d in get_json(OT_URL.format(*BBOX))["Datasets"]:
        d = d["Dataset"]
        gj = d["spatialCoverage"]["geo"]["geojson"]
        geom = shape(gj["features"][0]["geometry"]) if gj.get("features") else shape(gj)
        rows.append(dict(product=d["name"], product_id=d["identifier"]["value"], alt=d.get("alternateName"),
                         date=str(d.get("temporalCoverage")), geometry=geom))
    ot = gpd.GeoDataFrame(rows, crs=4326)
    ot = ot[~ot.product_id.str.startswith("USGS")]
    j = gpd.sjoin(g[["plot_id", "geometry"]], ot, predicate="within")
    j["cyear"] = j.date.str.extract(r"(\d{4})")[0].astype(float)
    j["source_rank"] = np.where(j.product_id.str.startswith("OT"), 4, 2)
    return pd.DataFrame(j[["plot_id", "product", "product_id", "alt", "cyear", "source_rank"]])


def wesm(g, path):
    """Plots x USGS WESM work units (start year of collection). Returns the same columns plus lpc_link."""
    w = gpd.read_file(path, bbox=BBOX, columns=["workunit", "collect_start", "lpc_category", "lpc_link"])
    j = gpd.sjoin(g[["plot_id", "geometry"]].to_crs(w.crs), w, predicate="within")
    j["cyear"] = pd.to_datetime(j.collect_start, errors="coerce").dt.year
    return pd.DataFrame(j.assign(product=j.workunit, product_id=j.workunit, source_rank=3)[
        ["plot_id", "product", "product_id", "cyear", "source_rank", "lpc_category", "lpc_link"]])


def main(wesm_path, max_gap=3):
    """Collect candidate flights per plot, pick the preferred one, write the catalog tables."""
    g = plots_gdf()
    m = pd.read_parquet(RAW / "plots_matched.parquet")
    aws = m.assign(product=m.product_name_AWS, product_id=m.product_name_AWS, cyear=m.collection_year_AWS,
                   source_rank=np.where(m.lidar_source == "noaa_dc", 2, 1)
                   )[["plot_id", "product", "product_id", "cyear", "source_rank"]]
    w = wesm(g, wesm_path)
    w = w[~w["product"].isin(m.product_name_AWS.str.replace("USGS_LPC_", "").str.replace(r"_LAS_\d{4}$", "", regex=True))]
    c = pd.concat([aws, opentopography(g), w], ignore_index=True)
    c = c.merge(g[["plot_id", "project", "year", "source_lidar_year", "source_lidar_unit"]], on="plot_id")
    c["gap"] = (c.cyear - c.year).abs()
    c["provider_flight"] = (c.cyear - c.source_lidar_year).abs() <= 1  # flights span two calendar years
    c["source"] = c.source_rank.map(SOURCES)
    c = c[c.gap <= max_gap].sort_values(["plot_id", "source_rank", "gap"])
    c.to_csv(CAT / "lidar_sources_by_plot.csv", index=False)
    best = c.drop_duplicates("plot_id")
    best.to_csv(CAT / "lidar_best_source.csv", index=False)
    pt = best.pivot_table(index="project", columns="source", values="plot_id", aggfunc="count", fill_value=0)
    pt["any_le_gap"] = pt.sum(axis=1)
    pt.insert(0, "n_plots", g.groupby("project").size())
    pt = pt.fillna(0).astype(int)
    pt.to_csv(CAT / "lidar_sources_by_project.csv")
    # plots with lidar within the gap only as plain LAZ tiles: dropped from the task (user, 2026-12-17)
    laz = best[best.source_rank >= 3][["plot_id", "project", "year", "source", "product", "cyear", "gap", "provider_flight"]]
    laz.to_csv(CAT / "dropped_laz_only_plots.csv", index=False)
    print(f"[04] {len(laz)} plots dropped: lidar within {max_gap} y only as plain LAZ tiles "
          f"({laz.groupby('project').size().to_dict()})")
    # DOGAMI project footprints (Oregon only; descriptive, no download path)
    dg = gpd.GeoDataFrame.from_features(get_json(DOGAMI_URL)["features"], crs=4326)
    jd = gpd.sjoin(g[["plot_id", "project", "year", "geometry"]], dg, predicate="within")
    pd.DataFrame(jd.drop(columns=["geometry", "index_right"])).to_csv(CAT / "dogami_projects_by_plot.csv", index=False)
    pd.set_option("display.width", 250)
    print(pt.to_string())
    print(f"[04] {best.plot_id.nunique()} of {len(g)} plots with public lidar within {max_gap} y; "
          f"{int(best.provider_flight.sum())} on the provider's own flight; "
          f"{int(c[c.source_rank <= 2].plot_id.nunique())} on a streamable source (EPT/COPC)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--wesm", default="/work/hdd/bjud/sammlapp/datasets_raw/usgs_wesm/WESM.gpkg")
    ap.add_argument("--max-gap", type=int, default=3)
    a = ap.parse_args()
    main(a.wesm, a.max_gap)
