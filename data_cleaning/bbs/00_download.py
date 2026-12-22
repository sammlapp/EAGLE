"""Stage 0: download the North American Breeding Bird Survey (BBS) release from ScienceBase.

Release: 2026 Release, 1966-2025, https://doi.org/10.5066/P144YU3S (ScienceBase item 6a0b0b0ab66b0188da36aedd, a child of
https://www.sciencebase.gov/catalog/item/52b1dfa8e4b0d9b325230cd9). A later release is a new item: change ITEM.
Files are checked against the MD5 that ScienceBase publishes; files already present with the right MD5 are kept.
Not downloaded: States.zip (10-stop summaries of the same counts) and VehicleData.csv (car counts).

Writes datasets/raw/BBS/ (files unmodified, zips also unpacked, SOURCE.md) and catalog/download_log.csv.

    pixi run python data_cleaning/bbs/00_download.py
"""

import hashlib
import json
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "datasets/raw/BBS"
CAT = Path(__file__).parent / "catalog"
ITEM = "6a0b0b0ab66b0188da36aedd"
SKIP = {"States.zip", "VehicleData.csv"}


def get(url):
    """Bytes of a URL."""
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research download)"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return r.read()


def md5(path):
    """MD5 hex digest of a file."""
    return hashlib.md5(path.read_bytes()).hexdigest()


def main():
    """Download, verify, unpack and log every file of the release."""
    RAW.mkdir(parents=True, exist_ok=True)
    CAT.mkdir(exist_ok=True)
    item = json.loads(get(f"https://www.sciencebase.gov/catalog/item/{ITEM}?format=json"))
    log_path = CAT / "download_log.csv"
    old = pd.read_csv(log_path).set_index("file") if log_path.exists() else None
    log = []
    for f in item["files"]:
        if f["name"] in SKIP:
            continue
        path, want = RAW / f["name"], f["checksum"]["value"]
        if path.exists() and md5(path) == want and old is not None and f["name"] in old.index:
            when = old.downloaded_utc[f["name"]]  # kept file: keep its original download time
        else:
            path.write_bytes(get(f["url"]))
            when = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            if md5(path) != want:
                raise RuntimeError(f"{f['name']}: MD5 differs from the one published by ScienceBase")
        if path.suffix == ".zip":
            with zipfile.ZipFile(path) as z:
                z.extractall(RAW)
        log.append({"file": f["name"], "url": f["url"], "uploaded_utc": f["dateUploaded"], "downloaded_utc": when,
                    "bytes": path.stat().st_size, "md5": want})
        print(f"{f['name']}: {path.stat().st_size:,} bytes, MD5 ok")
    log = pd.DataFrame(log)
    log.to_csv(log_path, index=False)
    (RAW / "SOURCE.md").write_text(f"# {item['title']}\n\n{item['citation']}\n\nDownloaded by data_cleaning/bbs/00_download.py.\n\n"
                                   + log.to_markdown(index=False) + "\n")


if __name__ == "__main__":
    main()
