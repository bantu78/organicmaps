#!/usr/bin/env python3
"""Export exact OSM name variants as a separate, unverified alias review layer."""
import argparse, csv, json, math, sys, xml.etree.ElementTree as ET
from pathlib import Path
from collections import defaultdict

ALIASES = {
 "PPT-074": ("Rue Maya-Maya", "Rue de Maya-Maya"),
 "PPT-075": ("Rue de Kinkala", "Rue Kinkala"),
 "PPT-085": ("Rue Franceville", "Rue de Franceville"),
 "PPT-095": ("Rue de la Pointe Hollandaise", "Avenue de la Pointe Hollandaise"),
 "PPT-099": ("Rue du Dispensaire", "Rue Dispensaire"),
}
NS="http://www.opengis.net/kml/2.2"
ET.register_namespace("",NS)

def build(roads, primary):
 if roads.get("type")!="FeatureCollection": raise ValueError("Expected road FeatureCollection")
 primary_ids={str((f.get("properties") or {}).get("osm_way_id")) for f in (primary or {}).get("features",[])}
 found=defaultdict(list); seen={}
 for f in roads.get("features",[]):
  p=f.get("properties") or {}; nm=str(p.get("name") or "").strip()
  for eid,(canonical,alias) in ALIASES.items():
   if nm.casefold()!=alias.casefold(): continue
   wid=str(p.get("osm_id") or str(f.get("id") or "").removeprefix("way/"))
   if not wid: continue
   if wid in seen and seen[wid]!=eid: raise ValueError(f"way/{wid} maps to multiple aliases")
   seen[wid]=eid
   if wid in primary_ids: continue
   g=f.get("geometry") or {}
   if g.get("type")!="LineString" or not isinstance(g.get("coordinates"),list) or len(g["coordinates"])<2:
    raise ValueError(f"way/{wid} has invalid original LineString")
   coords=[]
   for xy in g["coordinates"]:
    if len(xy)<2: raise ValueError(f"way/{wid} invalid coordinate")
    lon,lat=float(xy[0]),float(xy[1])
    if not math.isfinite(lon+lat) or not (-180<=lon<=180 and -90<=lat<=90): raise ValueError(f"way/{wid} invalid WGS84")
    coords.append([lon,lat])
   props={"inventory_entry_id":eid,"canonical_name":canonical,"possible_alias_name":alias,
    "osm_way_id":wid,"osm_source_name":nm,"highway":str(p.get("highway") or ""),
    "alias_status":"possible_alias_unverified","locality_status":"unresolved_spatial_review_required",
    "geometry_status":"original_way_candidate_unclipped","review_status":"pending",
    "warning":"OSM name variant only; alias identity and Poto-Poto locality are unverified. Do not merge or promote."}
   found[eid].append({"type":"Feature","id":"way/"+wid,"geometry":{"type":"LineString","coordinates":coords},"properties":props})
 features=[f for eid in ALIASES for f in found[eid]]
 rows=[{**f["properties"]} for f in features]
 summary={"alias_names_checked":len(ALIASES),"alias_names_with_matches":len(found),
  "raw_alias_way_count":sum(len(v) for v in found.values()),"new_way_count":len(features),
  "excluded_as_primary_duplicates":len(seen)-len(features),"all_pending":True,"validated_count":0,
  "note":"Name variant is a discovery clue only; no automatic alias or locality attribution."}
 root=ET.Element(f"{{{NS}}}kml"); doc=ET.SubElement(root,f"{{{NS}}}Document")
 ET.SubElement(doc,f"{{{NS}}}name").text="StreetFinder — alias OSM — revue seulement"
 for eid,fs in found.items():
  folder=ET.SubElement(doc,f"{{{NS}}}Folder"); ET.SubElement(folder,f"{{{NS}}}name").text=eid+" — "+ALIASES[eid][1]
  for f in fs:
   pm=ET.SubElement(folder,f"{{{NS}}}Placemark"); ET.SubElement(pm,f"{{{NS}}}name").text="À vérifier — "+f["properties"]["osm_way_id"]
   line=ET.SubElement(pm,f"{{{NS}}}LineString")
   ET.SubElement(line,f"{{{NS}}}coordinates").text=" ".join(f"{x},{y},0" for x,y in f["geometry"]["coordinates"])
 return {"type":"FeatureCollection","name":"Possible alias OSM — review only","metadata":summary,"features":features},rows,summary,ET.tostring(root,encoding="utf-8",xml_declaration=True)

def main():
 ap=argparse.ArgumentParser()
 ap.add_argument("--roads",type=Path,required=True); ap.add_argument("--primary",type=Path,required=True)
 ap.add_argument("--geojson",type=Path,required=True); ap.add_argument("--csv",type=Path,required=True)
 ap.add_argument("--summary",type=Path,required=True); ap.add_argument("--kml",type=Path,required=True)
 a=ap.parse_args()
 try:
  result,rows,summary,kml=build(json.loads(a.roads.read_text()),json.loads(a.primary.read_text()))
  for p in (a.geojson,a.csv,a.summary,a.kml): p.parent.mkdir(parents=True,exist_ok=True)
  a.geojson.write_text(json.dumps(result,ensure_ascii=False)+"\n")
  with a.csv.open("w",newline="",encoding="utf-8") as h:
   fields=list(rows[0]) if rows else ["inventory_entry_id","possible_alias_name","osm_way_id","review_status"]
   w=csv.DictWriter(h,fieldnames=fields); w.writeheader(); w.writerows(rows)
  a.summary.write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n"); a.kml.write_bytes(kml)
  print(json.dumps(summary,ensure_ascii=False))
 except Exception as e:
  print(f"alias review build failed: {e}",file=sys.stderr); return 2
 return 0
if __name__=="__main__": raise SystemExit(main())
