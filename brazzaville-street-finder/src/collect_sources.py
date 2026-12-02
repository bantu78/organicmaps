#!/usr/bin/env python3
"""Download existing road ways for Brazzaville from Overpass."""
from __future__ import annotations
import argparse, csv, json, time
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parents[1]
OVERPASS = "https://overpass-api.de/api/interpreter"
QUERY = r'''[out:json][timeout:180];
area["name"="Brazzaville"]["admin_level"~"[456]"]->.a;
(
  way["highway"](area.a);
);
out geom tags;'''

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--city", default="brazzaville")
    args = parser.parse_args()
    if args.city.lower() not in {"brazzaville", "brazzaville, congo"}:
        parser.error("Pour le moment, seule Brazzaville est configurée.")
    roads_dir = ROOT / "data" / "roads"
    results_dir = ROOT / "data" / "results"
    evidence_dir = ROOT / "data" / "evidence"
    for folder in (roads_dir, results_dir, evidence_dir): folder.mkdir(parents=True, exist_ok=True)
    print("Téléchargement des voies existantes depuis Overpass…")
    response = requests.post(OVERPASS, data={"data": QUERY}, timeout=240,
                             headers={"User-Agent": "BrazzavilleStreetFinder/0.1 (research tool)"})
    response.raise_for_status()
    payload = response.json()
    features, rows, unnamed = [], [], []
    for element in payload.get("elements", []):
        if element.get("type") != "way": continue
        tags = element.get("tags", {})
        geometry = element.get("geometry", [])
        if len(geometry) < 2: continue
        coords = [[p["lon"], p["lat"]] for p in geometry]
        props = {"osm_id": element["id"], "name": tags.get("name", ""),
                 "ref": tags.get("ref", ""), "highway": tags.get("highway", ""),
                 "surface": tags.get("surface", ""), "source": tags.get("source", ""),
                 "all_tags": json.dumps(tags, ensure_ascii=False)}
        features.append({"type":"Feature", "id":f"way/{element['id']}",
                         "geometry":{"type":"LineString", "coordinates":coords},
                         "properties":props})
        rows.append(props)
        if not props["name"]: unnamed.append(props)
    geojson = {"type":"FeatureCollection", "name":"Brazzaville roads (OSM/Overpass)", "features":features}
    (roads_dir / "brazzaville_roads.geojson").write_text(json.dumps(geojson, ensure_ascii=False), encoding="utf-8")
    fields = ["osm_id", "name", "ref", "highway", "surface", "source", "all_tags"]
    for path, data in [(roads_dir/"brazzaville_roads.csv", rows), (results_dir/"unnamed_roads.csv", unnamed)]:
        with path.open("w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader(); writer.writerows(data)
    metadata = {"source":"OpenStreetMap via Overpass API", "endpoint":OVERPASS,
                "query":QUERY, "retrieved_unix":int(time.time()),
                "ways_total":len(rows), "ways_without_name":len(unnamed),
                "note":"OSM tags are not proof of official street names."}
    (roads_dir/"source_metadata.json").write_text(json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8")
    template = evidence_dir/"claims_template.csv"
    if not template.exists():
        with template.open("w", newline="", encoding="utf-8-sig") as f:
            w=csv.writer(f); w.writerow(["proposed_name","osm_way_id","evidence_type","evidence_title","evidence_url_or_file","location_description","confidence","review_status","review_notes"])
    print(f"Terminé : {len(rows)} segments ; {len(unnamed)} sans nom.")
    print(f"GeoJSON : {roads_dir/'brazzaville_roads.geojson'}")
    print(f"CSV sans nom : {results_dir/'unnamed_roads.csv'}")

if __name__ == "__main__": main()
