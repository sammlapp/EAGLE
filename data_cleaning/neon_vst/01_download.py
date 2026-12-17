"""Download NEON Vegetation structure (DP1.10098.001) with neonutilities, one site at a time; save each table as parquet.

Run on Delta from the repo root (token from $NEON_API_KEY or --token; NEON requires one since June 2026):
    pixi run python data_cleaning/neon_vst/01_download.py --provisional [--sites SJER HARV]
--provisional adds NEON's provisional data (include_provisional=True) and uses by_site_provisional/; it carries
the fixes from issue 117604 (presence, nested-area and sampled-area fields) before they reach RELEASE-2027.
The release-only download of 2026-12-17 is kept in datasets/raw/neon_vst/release_only_20261217/.
One request for all sites lists ~1,100 site-months and hits NEON's rate limit (HTTP 429), so each site is fetched on
its own with retries and backoff into datasets/raw/neon_vst/by_site/<site>/; sites already there are skipped
(resumable). Then every table is stacked over the sites into datasets/raw/neon_vst/<table>.parquet; metadata tables
(variables_, validation_, categoricalCodes_, readme_, issueLog_) are taken once.
datasets/raw/neon_vst is a symlink to the data partition, $WORK/datasets_raw/neon_vst.
Outputs: datasets/raw/neon_vst/*.parquet, catalog/download_log.csv (sites, release, date UTC).
"""
import argparse, datetime as dt, os, time
from pathlib import Path
import pandas as pd
import neonutilities as nu

RAW = Path("datasets/raw/neon_vst")
SITES = Path("data_cleaning/neon_vst/catalog/neon_site_3dep_summary.csv")  # the 47 terrestrial sites
META = ("variables_", "validation_", "categoricalCodes_", "readme_", "issueLog_")


def fetch_site(site, token, provisional=False, tries=6):
    """Tables of one site ({name: DataFrame}); {} if NEON has no VST data there. Retries with backoff on errors."""
    for k in range(tries):
        try:
            return nu.load_by_product("DP1.10098.001", site=[site], package="basic", release="current",
                                      check_size=False, token=token, progress=False,
                                      include_provisional=provisional) or {}
        except ConnectionError as e:
            wait = 30 * 2 ** k
            print(f"[01] {site}: {str(e).strip().splitlines()[0]} -> retry in {wait} s", flush=True)
            time.sleep(wait)
        except Exception as e:  # neonutilities raises a plain error when a site has no data for the product
            if "no data" in str(e).lower() or "no files" in str(e).lower():
                print(f"[01] {site}: no VST data", flush=True)
                return {}
            raise
    raise RuntimeError(f"{site}: still failing after {tries} tries")


def main():
    """Fetch each site (skip done ones), stack the tables, append a line to the download log."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--sites", nargs="*", default=None, help="default: all 47 terrestrial sites")
    ap.add_argument("--token", default=os.environ.get("NEON_API_KEY"))
    ap.add_argument("--provisional", action="store_true", help="include provisional data (by_site_provisional/)")
    ap.add_argument("--pause", type=float, default=5.0, help="seconds between sites (rate limit)")
    a = ap.parse_args()
    sites = a.sites or pd.read_csv(SITES).site.tolist()
    by_site = RAW / ("by_site_provisional" if a.provisional else "by_site")
    for s in sites:
        d = by_site / s
        if (d / "_done").exists():
            continue
        tabs = fetch_site(s, a.token, a.provisional)
        d.mkdir(parents=True, exist_ok=True)
        for name, df in tabs.items():
            if isinstance(df, pd.DataFrame):
                df.to_parquet(d / f"{name}.parquet")
        (d / "_done").write_text(dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"))
        print(f"[01] {s}: {len(tabs)} tables", flush=True)
        time.sleep(a.pause)
    # stack every table over all downloaded sites (not only --sites), so a partial rerun keeps the full table
    names = sorted({p.stem for p in by_site.glob("*/*.parquet")})
    for name in names:
        parts = sorted(by_site.glob(f"*/{name}.parquet"))
        if name.startswith(META):
            parts = parts[:1]
        df = pd.concat([pd.read_parquet(p) for p in parts], ignore_index=True)
        df.to_parquet(RAW / f"{name}.parquet")
        print(f"[01] {name}: {len(df)} rows from {len(parts)} site file(s)")
    ppy = pd.read_parquet(RAW / "vst_perplotperyear.parquet")
    rel = sorted(set(ppy["release"].astype(str))) if "release" in ppy else ["?"]
    done = sorted(p.parent.name for p in by_site.glob("*/_done"))
    log = Path("data_cleaning/neon_vst/catalog/download_log.csv")
    row = pd.DataFrame([dict(product="DP1.10098.001", provisional=a.provisional, sites=" ".join(done),
                             releases=";".join(rel),
                             downloaded_utc=dt.datetime.now(dt.timezone.utc).replace(tzinfo=None).isoformat(timespec="seconds"))])
    old = pd.read_csv(log) if log.exists() else None
    pd.concat([old, row], ignore_index=True).to_csv(log, index=False)

if __name__ == "__main__":
    main()
