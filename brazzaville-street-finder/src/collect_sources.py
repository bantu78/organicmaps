#!/usr/bin/env python3
"""Download existing road ways for Brazzaville from Overpass."""
from __future__ import annotations

import argparse
import csv
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

ROOT = Path(__file__).resolve().parents[1]
OVERPASS_ENDPOINTS = (
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://overpass.private.coffee/api/interpreter",
)
# Verified in Overpass Turbo: Brazzaville commune, not the department.
# OSM relation 16370691 is tagged boundary=administrative, admin_level=5.
CITY_BOUNDARY_RELATION_ID = 16370691
CITY_BOUNDARY_NAME = "Brazzaville (commune)"
CITY_ADMIN_LEVEL = "5"
QUERY = rf"""[out:json][timeout:180];
relation({CITY_BOUNDARY_RELATION_ID})->.boundary;
.boundary map_to_area->.city;
way["highway"](area.city);
out geom tags;"""

FIELDS = ["osm_id", "name", "name_fr", "official_name", "alt_name", "loc_name", "old_name", "ref", "highway", "surface", "source", "all_tags"]

NAME_FIELDS = ("name", "name_fr", "official_name", "alt_name", "loc_name", "old_name")


def has_usable_name(tags: dict[str, Any]) -> bool:
    """Return whether an OSM way has any usable primary or alternate name/reference."""
    return any(str(tags.get(key, "")).strip() for key in NAME_FIELDS)


def parse_overpass(payload: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Convert an Overpass response to rows and GeoJSON features."""
    elements = payload.get("elements")
    if not isinstance(elements, list):
        raise ValueError("Réponse Overpass invalide : champ 'elements' absent ou incorrect.")

    rows: list[dict[str, Any]] = []
    features: list[dict[str, Any]] = []
    for element in elements:
        if not isinstance(element, dict) or element.get("type") != "way":
            continue
        geometry = element.get("geometry")
        if not isinstance(geometry, list) or len(geometry) < 2:
            continue
        try:
            coordinates = [[float(point["lon"]), float(point["lat"])] for point in geometry]
            osm_id = str(element["id"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Géométrie ou identifiant invalide pour une voie : {exc}") from exc

        tags = element.get("tags") or {}
        if not isinstance(tags, dict):
            raise ValueError(f"Tags invalides pour way/{osm_id}.")
        props = {
            "osm_id": osm_id,
            "name": tags.get("name", ""),
            "name_fr": tags.get("name:fr", ""),
            "official_name": tags.get("official_name", ""),
            "alt_name": tags.get("alt_name", ""),
            "loc_name": tags.get("loc_name", ""),
            "old_name": tags.get("old_name", ""),
            "ref": tags.get("ref", ""),
            "highway": tags.get("highway", ""),
            "surface": tags.get("surface", ""),
            "source": tags.get("source", ""),
            "all_tags": json.dumps(tags, ensure_ascii=False, sort_keys=True),
        }
        rows.append(props)
        features.append({
            "type": "Feature",
            "id": f"way/{osm_id}",
            "geometry": {"type": "LineString", "coordinates": coordinates},
            "properties": props,
        })
    return rows, features


def download_overpass(session: requests.Session | None = None) -> tuple[dict[str, Any], str]:
    """Try configured Overpass instances and fail with useful diagnostics."""
    client = session or requests.Session()
    errors: list[str] = []
    headers = {"User-Agent": "BrazzavilleStreetFinder/0.3 (open-data research tool)"}
    for endpoint in OVERPASS_ENDPOINTS:
        for attempt in range(2):
            try:
                response = client.post(endpoint, data={"data": QUERY}, timeout=(20, 240), headers=headers)
                response.raise_for_status()
                payload = response.json()
                if not isinstance(payload, dict) or not isinstance(payload.get("elements"), list):
                    raise ValueError("réponse JSON sans liste 'elements'")
                return payload, endpoint
            except (requests.RequestException, ValueError) as exc:
                errors.append(f"{endpoint} (essai {attempt + 1}) : {exc}")
                if attempt == 0:
                    time.sleep(2)
    raise RuntimeError("Tous les serveurs Overpass ont échoué :\n- " + "\n- ".join(errors))


def write_outputs(
    rows: list[dict[str, Any]],
    features: list[dict[str, Any]],
    endpoint: str,
    output_root: Path,
) -> None:
    """Write one isolated collection run; never overwrite reference datasets."""
    roads_dir = output_root / "roads"
    results_dir = output_root / "results"
    evidence_dir = output_root / "evidence"
    for folder in (roads_dir, results_dir, evidence_dir):
        folder.mkdir(parents=True, exist_ok=True)

    unnamed = [row for row in rows if not has_usable_name({key: row.get(key, "") for key in NAME_FIELDS})]
    geojson = {
        "type": "FeatureCollection",
        "name": "Brazzaville roads (OSM/Overpass)",
        "features": features,
    }
    (roads_dir / "brazzaville_roads.geojson").write_text(
        json.dumps(geojson, ensure_ascii=False), encoding="utf-8"
    )
    for path, data in (
        (roads_dir / "brazzaville_roads.csv", rows),
        (results_dir / "unnamed_roads.csv", unnamed),
    ):
        with path.open("w", newline="", encoding="utf-8-sig") as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(data)

    metadata = {
        "source": "OpenStreetMap via Overpass API",
        "endpoint": endpoint,
        "boundary": {
            "name": CITY_BOUNDARY_NAME,
            "osm_relation_id": CITY_BOUNDARY_RELATION_ID,
            "admin_level": CITY_ADMIN_LEVEL,
            "selection_method": "relation ID -> map_to_area",
        },
        "query": QUERY,
        "retrieved_unix": int(time.time()),
        "ways_total": len(rows),
        "ways_without_name": len(unnamed),
        "unnamed_criteria": "No non-empty value in name, name:fr, official_name, alt_name, loc_name or old_name; ref alone is not a street name.",
        "note": "OSM tags are not proof of official street names.",
    }
    (roads_dir / "source_metadata.json").write_text(
        json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    template = evidence_dir / "claims_template.csv"
    if not template.exists():
        with template.open("w", newline="", encoding="utf-8-sig") as handle:
            writer = csv.writer(handle)
            writer.writerow([
                "proposed_name", "osm_way_id", "evidence_type", "evidence_title",
                "evidence_url_or_file", "location_description", "confidence",
                "review_status", "review_notes",
            ])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--city", default="brazzaville")
    parser.add_argument(
        "--output-dir",
        type=Path,
        help="Dossier de sortie dédié (par défaut : data/collection_runs/<horodatage UTC>).",
    )
    args = parser.parse_args()
    if args.city.lower() not in {"brazzaville", "brazzaville, congo"}:
        parser.error("Pour le moment, seule Brazzaville est configurée.")

    print(
        f"Téléchargement des voies dans {CITY_BOUNDARY_NAME} "
        f"(relation OSM {CITY_BOUNDARY_RELATION_ID}, admin_level={CITY_ADMIN_LEVEL})…"
    )
    payload, endpoint = download_overpass()
    rows, features = parse_overpass(payload)
    if not rows:
        raise SystemExit(
            f"Aucune voie retournée pour la relation OSM {CITY_BOUNDARY_RELATION_ID}. "
            "Vérifier la relation et la disponibilité de la zone Overpass."
        )
    run_stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S_%fZ")
    output_root = args.output_dir or (ROOT / "data" / "collection_runs" / run_stamp)
    if output_root.exists() and any(output_root.iterdir()):
        raise SystemExit(f"Refus d'écraser un dossier de sortie non vide : {output_root}")
    write_outputs(rows, features, endpoint, output_root)
    unnamed_count = sum(not has_usable_name({key: row.get(key, "") for key in NAME_FIELDS}) for row in rows)
    print(f"Terminé : {len(rows)} segments ; {unnamed_count} sans nom.")
    print(f"Serveur utilisé : {endpoint}")
    print(f"Dossier de cette collecte : {output_root}")
    print(f"GeoJSON : {output_root / 'roads/brazzaville_roads.geojson'}")
    print(f"CSV sans nom : {output_root / 'results/unnamed_roads.csv'}")


if __name__ == "__main__":
    main()
