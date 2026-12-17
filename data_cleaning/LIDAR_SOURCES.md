# Airborne lidar sources beyond the AWS 3DEP index

**In the pipeline since 2026-12-17: NOAA Digital Coast EPTs** (registry `datasets/NOAA_digital_coast/`, opt-in pairing
`eagle_als.match.match_3dep(..., sources=("AWS", "NOAA"))`, fetched by `eagle_als.fetch` like 3DEP; first used by
`pnw_cms`). Plain-LAZ sources (USGS legacy projects, OpenTopography, state portals) are not: datasets drop sites whose
only lidar is there and say so in their README.

Reference notes (2026-12-17), written while looking for lidar for the PNW CMS plots (`data_cleaning/pnw_cms/`). The
cookie pipeline (`eagle_als.fetch`) only reads USGS 3DEP EPT from `s3://usgs-lidar-public`, through the registry
`datasets/USGS_3dep/usgs_3dep_resources_AWS.geojson`. Many older, project-funded flights (USFS, BLM, state consortia,
universities) never reached that bucket but are public elsewhere. This note lists where, how they are served, and how
they differ from 3DEP.

Rows marked *measured* come from `data_cleaning/pnw_cms/05_probe_lidar_sources.py` (`pnw_cms/catalog/lidar_source_probe.csv`):
real points sampled near PNW plots. The rest is from the providers' listings checked on this date, or general knowledge
of the specifications (marked *spec*); verify those before relying on them.

## Where to look: the OpenTopography catalog

One API call lists point-cloud datasets from OpenTopography and the federated USGS 3DEP and NOAA collections, with
footprints and acquisition dates (no key needed):

    https://portal.opentopography.org/API/otCatalog?productFormat=PointCloud&minx=..&miny=..&maxx=..&maxy=..&detail=true&outputFormat=json&include_federated=true

Fields: `name`, `identifier.value` (tells the host, below), `alternateName` (OpenTopography short name = bucket
folder), `temporalCoverage` (date or "start / end"), `spatialCoverage` (GeoJSON footprint), `url` (DOI), `description`,
`keywords`. No density, sensor or classification fields: read those from the data or the dataset's metadata report.
`data_cleaning/pnw_cms/04_lidar_sources.py` shows the query and the plot join.

CONUS on 2026-12-17: 3,563 datasets.

| id form | host | datasets (CONUS) | storage and access | streaming-friendly? |
|---|---|---|---|---|
| e.g. `IL_19County_2_D24` | USGS 3DEP (federated) | 2,192 | EPT on `s3://usgs-lidar-public` (what we use) + plain LAZ tiles on rockyweb | **yes** (EPT) |
| numeric, e.g. `519` | NOAA Digital Coast (federated) | 830 | `s3://noaa-nos-coastal-lidar-pds`: `entwine/geoid18/<id>/ept.json` (EPT) and `laz/geoid18/<id>/*.copc.laz` (COPC tiles) | **yes**: EPT for 60/60 sampled, COPC for 59/60 |
| `OTLAS.*` | OpenTopography-hosted (NCALM, research flights, legacy consortia) | 389 | plain LAZ tiles + tile-index shapefile (zip), sometimes LAStools `.lax`, on `https://opentopography.s3.sdsc.edu/pc-bulk/<alternateName>/` | **no**: download whole tiles (small, often 1-30 MB). 32/37 sampled are in `pc-bulk`; the rest are elsewhere or restricted |
| `OTDS.*` | OpenTopography community datasets | 152 | various, not in `pc-bulk`; includes **SfM photogrammetry** and TLS clouds, not airborne lidar | no; check each |

Not in the catalog:

| source | what | access | streaming-friendly? |
|---|---|---|---|
| USGS LPC projects not on AWS EPT (WESM, `lpc_category` "Does not meet", reason "LPC predates v1.0 or draft LBS") | legacy 2003-2012 USFS / state flights (e.g. `ID_PRIEST_2011`, `OR_SOUTHCOAST_2008`, `OR_DAMON_USFS_2007`, `ID_DECEPTION_2011`) | plain LAZ tiles on `rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/LPC/Projects/<project>/<workunit>/LAZ/` (HTTP range ok); tile footprints in `<workunit>.vpc` (STAC-like JSON) or `0_file_download_links.txt`. WESM: `https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/metadata/WESM.gpkg` (3.9 GB, every work unit with `lpc_link`; a copy is at `$WORK/datasets_raw/usgs_wesm/`) | no: plain LAZ, but the `.vpc` lets you fetch only the tiles under a site. Recent USGS projects are also plain LAZ on rockyweb (no COPC there) |
| DOGAMI (Oregon Lidar Consortium) | most Oregon lidar since 2007 | lidar viewer; downloads as ZIPs per 18 km tile; project footprints: ArcGIS layer `gis.dogami.oregon.gov/arcgis/rest/services/lidar/DOGAMI_Lidar_Project_Status/MapServer/1` | no. Much of it is mirrored by NOAA (EPT), so check NOAA first |
| Washington DNR lidar portal | most Washington lidar | whole-project ZIP downloads from a web map (`lidarportal.dnr.wa.gov`, `download?ids=`); no index API found | no |
| Idaho Lidar Consortium | Idaho project flights | ArcGIS web map; several old ILC flights are on OpenTopography (`ILC03_StJoe`, `ILC08_SFSalmon`, ...) | no |

Practical:

- **S3 listings return at most 1,000 keys per request**: page with `continuation-token` (the 3DEP bucket has 2,302
  top-level products on 2026-12-17). An unpaged listing silently looks complete.
- **Our AWS registry lags the bucket**: 25 products in `usgs-lidar-public` were not in
  `usgs_3dep_resources_AWS.geojson` on 2026-12-17 (e.g. `ID_NCentral_1/4/5/6_D22`, `USGS_LPC_WA_Western_North_2016_LAS_2018`,
  `CA_NorthernCA_*_B22`). Refresh with `src/streaming/3dep/fetch_3dep_metadata.py` + the `leaf_on` steps
  (`datasets/USGS_3dep/README.md`).
- Reading NOAA EPT with PDAL works like 3DEP, but **the storage CRS differs per dataset** (e.g. NAD83(NSRS2007) / UTM 10N +
  NAVD88 for NOAA 519; 3DEP EPT is always EPSG:3857). The NOAA registry stores it per dataset (`storage_crs`, `z_to_m`;
  on 2026-12-17 all 845 EPTs are metric UTM with Z in metres) and `eagle_als.fetch` uses it. *Measured*: a 30 m disc
  from NOAA 519 streamed in 1.2 s; 50 m cookies 1-2 s.

## How these products differ from 3DEP

3DEP is itself mixed: products follow the Lidar Base Specification (LBS) in force when they were flown, and WESM's
`lpc_category` ("Meets", "Meets with variance", "Does not meet") and `ql` say how well. The other hosts add older and
research flights with no common standard. Differences that matter for cookies and features:

| aspect | 3DEP (modern, LBS v1.2+; QL1/QL2) | legacy 3DEP, NOAA, OpenTopography, state portals |
|---|---|---|
| noise classes | *spec*: low noise 7 and high noise 18 required; *measured* `ID_NorthernID_1_2019`: classes 1, 2, 7, 18 | often **no noise class**: *measured* classes {1, 2} only in NOAA 519 (DOGAMI 2008), 8857 (OLC 2013), 9100 (USFS 2007), USGS `ID_PRIEST_2011`; {0, 2} in `USGS_LPC_ID_SaintJoe_2003`. NOAA 8871 (USFS 2016) has 7 and 18, `ILC08_SFSalmon` has 7. So `eagle_als.fetch.NOISE_FILTER` removes nothing there: add a statistical outlier filter or height-above-ground bounds |
| other classes | *spec*: water 9, bridge 17, ignored ground 20 ... | only ground / unclassified in many legacy sets (no water, no buildings). NOAA's coastal collections include **topobathy** classes (40 bathymetric bottom, 41 water surface, 45 water column): drop them for land vegetation |
| overlap / withheld | LAS 1.4 overlap and withheld flags | LAS 1.2 files may mark overlap points as **class 12** instead (doubles density in overlaps if kept); none seen in the samples, check per product |
| density | QL2 >= 2 pts/m2, QL1/QL0 >= 8 (*spec*); *measured* `ID_NorthernID_1_2019` 7.0 pts/m2 | *measured*: 0.56 pts/m2 (SaintJoe 2003, on AWS), 6.9 (Malheur 2007), 10.4 (Ochoco 2013), 12.5 (Fremont-Winema 2016), 18.1 (South Coast 2008); NCALM research flights often > 10. Wider range than modern 3DEP in both directions |
| returns | up to 5-7 returns per pulse (*measured* 7) | *measured* max 4 returns in every older sample; **`NumberOfReturns` = 0 on every point of `USGS_LPC_ID_SaintJoe_2003`** (no GpsTime either), so return-based metrics are undefined there |
| ground classification | vendor ground filter under the LBS | ground share varies with density and vendor (*measured* 1-35% of points); sparse old flights have few ground points under dense canopy, so HAG is less reliable |
| CRS in the file | WKT in LAS 1.4 headers; EPT `srs` filled | *measured*: `ID_PRIEST_2011` tiles (LAS 1.2, format 1) carry **no CRS at all**; take it from the project metadata XML. Older tiles may also use US survey feet |
| vertical datum | NAVD88 (geoid varies by year) | NOAA's `geoid18` paths are converted to NAVD88 / GEOID18; others vary (some ellipsoidal). Irrelevant after HAG normalization, relevant for absolute Z |
| sensors | linear-mode discrete return; some recent QL1 from single-photon / Geiger-mode sensors (different noise and canopy penetration) | 2003-2010 linear-mode sensors with lower pulse rates; research flights may be full-waveform derived; `OTDS` includes SfM point clouds (no canopy penetration) and TLS |
| season | leaf-on/off recorded for our registry (`leaf_on`) | not recorded centrally; read the dataset report or GPS time |

Consequence for the benchmark: cookies from these sources are not exchangeable with 3DEP cookies without a common
cleaning step (noise removal independent of class codes, dropping classes 12 and 40-45, HAG bounds), and features may
shift with density and return information. Keep the source in the eval table (a `lidar_source` column) so results can
be split by it, and treat a non-3DEP set as its own test condition (as for the NEON AOP-only units).
