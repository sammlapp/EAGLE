"""Download NEON Vegetation structure (DP1.10098.001) for all sites with neonutilities; save each table as parquet.

DRAFT, untested (written in a session that cannot reach data.neonscience.org). Run on Delta from the repo root:
    pixi run python data_cleaning/neon_vst/01_download.py [--sites SJER HARV] [--token $NEON_TOKEN]
Inputs: NEON API. Outputs: datasets/raw/neon_vst/<table>.parquet, catalog/download_log.csv (release, date UTC).
"""
import argparse, datetime as dt
from pathlib import Path
import pandas as pd
import neonutilities as nu

RAW = Path("datasets/raw/neon_vst")

def main():
    """Fetch, stack and save every DP1.10098 table; append a line to the download log."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--sites", nargs="*", default=["all"])
    ap.add_argument("--token", default=None)
    a = ap.parse_args()
    # -> dict {table_name: DataFrame}: vst_perplotperyear, vst_mappingandtagging, vst_apparentindividual,
    #    vst_shrubgroup, vst_non-woody, variables_10098, validation_10098, ...
    tabs = nu.load_by_product("DP1.10098.001", site=a.sites if a.sites != ["all"] else "all",
                              package="basic", release="current", check_size=False, token=a.token)
    RAW.mkdir(parents=True, exist_ok=True)
    for name, df in tabs.items():
        if isinstance(df, pd.DataFrame):
            df.to_parquet(RAW / f"{name}.parquet")
    rel = sorted(set(tabs["vst_perplotperyear"]["release"])) if "release" in tabs["vst_perplotperyear"] else ["?"]
    log = Path("data_cleaning/neon_vst/catalog/download_log.csv")
    pd.DataFrame([dict(product="DP1.10098.001", sites=" ".join(a.sites), releases=";".join(rel),
                       downloaded_utc=dt.datetime.utcnow().isoformat(timespec="seconds"))]).to_csv(
        log, mode="a", header=not log.exists(), index=False)

if __name__ == "__main__":
    main()
