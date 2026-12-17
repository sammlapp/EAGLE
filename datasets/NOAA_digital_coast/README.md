# NOAA Digital Coast EPT registry

`noaa_dc_resources_AWS.geojson`: one feature per NOAA Digital Coast lidar dataset with an EPT on the public bucket
`s3://noaa-nos-coastal-lidar-pds` (845 of 929 catalogued NOAA datasets on 2026-12-17). The second lidar source of the
pipeline, next to USGS 3DEP (`datasets/USGS_3dep/`); added 2026-12-17 for datasets whose plots lie outside 3DEP (first
use: `pnw_cms`). Despite the name, NOAA hosts much inland lidar too: state consortia (e.g. Oregon Lidar Consortium /
DOGAMI), USFS and BLM flights.

Built by `src/streaming/noaa/fetch_noaa_metadata.py` (~15 s, network): footprints and dates from the OpenTopography
catalog API (federated NOAA records), CRS / vertical unit / point count from each `ept.json`.

| column | meaning |
|---|---|
| `name` | `NOAA_DC_<id>`: the product id used everywhere (`product_name_AWS`, `als_site_id`, cookie `meta["tile"]`) |
| `noaa_id`, `title` | NOAA Digital Coast dataset id and title |
| `url` | `entwine/geoid18/<id>/ept.json` (NAVD88 / GEOID18 heights) |
| `copc_prefix` | folder of the COPC tiles of the same data (`laz/geoid18/<id>/`) |
| `storage_crs` | horizontal CRS of the EPT (per dataset; all metric UTM on 2026-12-17). 3DEP EPTs are all EPSG:3857 |
| `z_to_m`, `vert_crs` | vertical unit factor (all 1.0) and vertical CRS name |
| `count` | points in the EPT |
| `collect_start`, `collect_end`, `collection_year` | acquisition window from the catalog; `collection_year` = start year (15 datasets have none and are never matched) |
| `topobathy` | title mentions bathymetry (235); kept for matching (they cover land too), `eagle_als.fetch` drops classes 40-45 from NOAA cookies |
| `source` | `noaa_dc` |

How it is used:

- Pairing: `eagle_als.match.match_3dep(df, ..., sources=("AWS", "NOAA"))` (opt-in; default 3DEP only). Nearest year
  over both registries, tie -> 3DEP; `lidar_source` column = `usgs_3dep` / `noaa_dc`.
- Fetching: `eagle_als.fetch.fetch_cookie(name, lat, lon, radius)` resolves `NOAA_DC_*` names here (`ept_tile`) and
  reads in the dataset's own CRS. The cookie cache (`python -m eagle_als.cache`) needs nothing else.
- Not used by pre-training: `tile_index()` and the square sampler stay 3DEP only.

Differences from 3DEP to keep in mind (older flights without noise classes, at most 4 returns, density 5-18 pts/m2,
dates from the catalog rather than WESM): `data_cleaning/LIDAR_SOURCES.md`. Refresh: rerun the build script; existing
names never change (they are NOAA ids).
