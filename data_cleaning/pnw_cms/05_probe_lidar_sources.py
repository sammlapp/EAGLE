"""Sample real points from each kind of lidar source near PNW CMS plots: classes, density, returns, noise share.

EPT sources (AWS 3DEP, NOAA): a 200 x 200 m box at a plot of the named project. Plain LAZ sources (USGS legacy,
OpenTopography): one whole tile, downloaded to argv[1] (default /tmp/lidar_probe; density over the tile's bounding box, so a lower bound).
Output: data_cleaning/pnw_cms/catalog/lidar_source_probe.csv. Used for data_cleaning/LIDAR_SOURCES.md.
"""
import json, time, urllib.request, numpy as np, pandas as pd, pdal
from pyproj import Transformer
import sys, os
S=(sys.argv[1] if len(sys.argv) > 1 else "/tmp/lidar_probe") + "/"
os.makedirs(S + "tiles", exist_ok=True)
p=pd.read_parquet('datasets/raw/PNW_CMS/derived/plots_metric.parquet').set_index("project")
def ept(url, lat, lon, R=100):
    """Points of an EPT in a 2R box around lat/lon (storage CRS from ept.json). Returns (array, area m2)."""
    srs=json.load(urllib.request.urlopen(url))["srs"]; h=f"EPSG:{srs['horizontal']}"
    x,y=Transformer.from_crs(4326,h,always_xy=True).transform(lon,lat)
    pad=R/np.cos(np.radians(lat)) if h=="EPSG:3857" else R
    pl=pdal.Pipeline(json.dumps([{"type":"readers.ept","filename":url,"bounds":f"([{x-pad},{x+pad}],[{y-pad},{y+pad}])","threads":8}]))
    pl.execute(); a=pl.arrays[0]
    return a, (2*pad)**2 if h!="EPSG:3857" else (2*R)**2
def laz(url):
    """Download one LAZ tile and read it. Returns (array, bbox area in file units, horizontal unit)."""
    f=S+"tiles/"+url.split("/")[-1]
    urllib.request.urlretrieve(url,f)
    pl=pdal.Pipeline(json.dumps([{"type":"readers.las","filename":f}])); pl.execute(); a=pl.arrays[0]
    md=pl.metadata["metadata"]["readers.las"]
    area=(a["X"].max()-a["X"].min())*(a["Y"].max()-a["Y"].min())
    unit=md.get("srs",{}).get("units",{}).get("horizontal","?")
    return a, area, unit
def stats(name,a,area,extra=""):
    """Class shares, density, returns and Z spread of one sample; prints and returns a dict."""
    c=dict(zip(*np.unique(a["Classification"],return_counts=True)))
    tot=len(a); f=lambda k: round(100*c.get(k,0)/tot,2)
    z=a["Z"]; q=np.percentile(z,[0.01,50,99.99])
    first=(a["ReturnNumber"]==1).sum()
    out=dict(source=name,points=tot,pts_per_unit2=round(tot/area,2),first_ret_per_unit2=round(first/area,2),
        classes=",".join(str(int(k)) for k in c), pct_unclass_1=f(1), pct_ground_2=f(2), pct_noise_7_18=round(f(7)+f(18),2),
        pct_withheld=round(100*a["Withheld"].mean(),2) if "Withheld" in a.dtype.names else None,
        pct_overlap_flag=round(100*a["Overlap"].mean(),2) if "Overlap" in a.dtype.names else None,
        max_returns=int(a["NumberOfReturns"].max()), z_outlier_span=round(float(q[2]-q[0]),1), extra=extra)
    print(out, flush=True); return out
rows=[]
def run(name,fn):
    """Run one probe, append its stats row; report failures without stopping."""
    t=time.time()
    try:
        r=fn(); rows.append(stats(name,*r[:2],extra=(r[2] if len(r)>2 else "")+f" {time.time()-t:.0f}s"))
    except Exception as e: print(name,"FAILED",e)
pl=lambda pr: (p.loc[pr].lat.iloc[0], p.loc[pr].lon.iloc[0])
AWS="https://s3-us-west-2.amazonaws.com/usgs-lidar-public/{}/ept.json"
NOAA="https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/entwine/geoid18/{}/ept.json"
run("AWS 3DEP USGS_LPC_ID_SaintJoe_2003 (legacy reprocessed)", lambda: ept(AWS.format("USGS_LPC_ID_SaintJoe_2003_LAS_2015"),*pl("StJoe")))
run("AWS 3DEP ID_NorthernID_1_2019 (modern QL)", lambda: ept(AWS.format("ID_NorthernID_1_2019"),*pl("CampDawson2017")))
run("NOAA 519 DOGAMI South Coast 2008", lambda: ept(NOAA.format(519),*pl("CoosBay")))
run("NOAA 8871 USFS Fremont-Winema Blue Mile 2016", lambda: ept(NOAA.format(8871),*p[p.source_lidar_unit=="BlueMile"][["lat","lon"]].iloc[0]))
run("NOAA 8857 OLC West Ochoco 2013", lambda: ept(NOAA.format(8857),*p[p.source_lidar_unit=="OchocoWest"][["lat","lon"]].iloc[0]))
run("NOAA 9100 USFS Malheur Damon 2007", lambda: ept(NOAA.format(9100),*pl("Damon")))
run("USGS legacy LAZ ID_PRIEST_2011 (tile 1)", lambda: laz("https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/LPC/Projects/legacy/ID_PRIEST_2011/LAZ/USGS_LPC_ID_PRIEST_2011_000001.laz"))
run("OpenTopography ILC08_SFSalmon 2008 (tile ot_Bin_003)", lambda: laz("https://opentopography.s3.sdsc.edu/pc-bulk/ILC08_SFSalmon/ot_Bin_003.laz"))
pd.DataFrame(rows).to_csv("data_cleaning/pnw_cms/catalog/lidar_source_probe.csv",index=False)
