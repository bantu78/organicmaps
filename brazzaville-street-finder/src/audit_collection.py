#!/usr/bin/env python3
"""Read-only structural audit for one Brazzaville Street Finder collection run."""
from __future__ import annotations

import argparse
import csv
import json
import math
from collections import Counter
from pathlib import Path
from typing import Any

NAME_FIELDS = ("name", "name_fr", "official_name", "alt_name", "loc_name", "old_name")
# Deliberately broad sanity envelope, not an official municipal boundary.
BRAZZAVILLE_SANITY_BOUNDS = {"west": 14.9, "east": 15.6, "south": -4.7, "north": -3.9}


def has_name(properties: dict[str, Any]) -> bool:
    return any(str(properties.get(field, "")).strip() for field in NAME_FIELDS)


def audit_collection(input_dir: Path) -> dict[str, Any]:
    roads = input_dir / "roads"
    geojson_path = roads / "brazzaville_roads.geojson"
    csv_path = roads / "brazzaville_roads.csv"
    unnamed_path = input_dir / "results" / "unnamed_roads.csv"
    metadata_path = roads / "source_metadata.json"

    errors: list[str] = []
    warnings: list[str] = []
    for path in (geojson_path, csv_path, unnamed_path, metadata_path):
        if not path.is_file():
            errors.append(f"Fichier obligatoire absent : {path.relative_to(input_dir)}")
    if errors:
        return {"status": "FAIL", "input_dir": str(input_dir), "errors": errors, "warnings": warnings}

    try:
        geojson = json.loads(geojson_path.read_text(encoding="utf-8"))
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return {"status": "FAIL", "input_dir": str(input_dir), "errors": [f"JSON illisible : {exc}"], "warnings": warnings}

    features = geojson.get("features") if isinstance(geojson, dict) else None
    if not isinstance(features, list):
        errors.append("GeoJSON invalide : 'features' doit être une liste.")
        features = []

    csv_rows: list[dict[str, str]] = []
    unnamed_rows: list[dict[str, str]] = []
    try:
        with csv_path.open(encoding="utf-8-sig", newline="") as handle:
            csv_rows = list(csv.DictReader(handle))
        with unnamed_path.open(encoding="utf-8-sig", newline="") as handle:
            unnamed_rows = list(csv.DictReader(handle))
    except (OSError, csv.Error) as exc:
        errors.append(f"CSV illisible : {exc}")

    ids: list[str] = []
    highway_counts: Counter[str] = Counter()
    named_count = 0
    unnamed_count = 0
    invalid_geometry = 0
    invalid_coordinates = 0
    out_of_bounds_coordinates = 0
    geometry_signatures: Counter[tuple] = Counter()
    coordinate_values: list[tuple[float, float]] = []

    for index, feature in enumerate(features):
        if not isinstance(feature, dict):
            errors.append(f"Feature #{index} n'est pas un objet.")
            continue
        props = feature.get("properties") or {}
        if not isinstance(props, dict):
            errors.append(f"Feature #{index} : properties invalide.")
            props = {}
        osm_id = str(props.get("osm_id") or "").strip()
        if not osm_id:
            errors.append(f"Feature #{index} sans properties.osm_id.")
        else:
            ids.append(osm_id)
        highway = str(props.get("highway") or "").strip() or "(absent)"
        highway_counts[highway] += 1
        if has_name(props):
            named_count += 1
        else:
            unnamed_count += 1

        geometry = feature.get("geometry")
        if not isinstance(geometry, dict):
            geometry = {}
        coords = geometry.get("coordinates")
        if geometry.get("type") != "LineString" or not isinstance(coords, list) or len(coords) < 2:
            invalid_geometry += 1
            continue
        clean_coords = []
        for point in coords:
            try:
                lon, lat = float(point[0]), float(point[1])
                if not math.isfinite(lon) or not math.isfinite(lat) or not (-180 <= lon <= 180) or not (-90 <= lat <= 90):
                    raise ValueError("coordonnées hors plage")
                clean_coords.append((lon, lat))
                coordinate_values.append((lon, lat))
                b = BRAZZAVILLE_SANITY_BOUNDS
                if not (b["west"] <= lon <= b["east"] and b["south"] <= lat <= b["north"]):
                    out_of_bounds_coordinates += 1
            except (TypeError, ValueError, IndexError):
                invalid_coordinates += 1
        if len(clean_coords) >= 2:
            geometry_signatures[tuple(clean_coords)] += 1

    duplicate_ids = len(ids) - len(set(ids))
    duplicate_geometries = sum(count - 1 for count in geometry_signatures.values() if count > 1)
    if duplicate_ids:
        errors.append(f"{duplicate_ids} identifiant(s) OSM dupliqué(s).")
    if invalid_geometry:
        errors.append(f"{invalid_geometry} géométrie(s) invalide(s) ou non LineString.")
    if invalid_coordinates:
        errors.append(f"{invalid_coordinates} coordonnée(s) invalide(s).")
    if len(features) != len(csv_rows):
        errors.append(f"Comptage GeoJSON/CSV incohérent : {len(features)} contre {len(csv_rows)}.")
    if unnamed_count != len(unnamed_rows):
        errors.append(f"Comptage des voies sans nom incohérent : GeoJSON={unnamed_count}, CSV={len(unnamed_rows)}.")
    if metadata.get("ways_total") != len(features):
        errors.append(f"Métadonnées ways_total={metadata.get('ways_total')} mais GeoJSON={len(features)}.")
    if metadata.get("ways_without_name") != unnamed_count:
        errors.append(f"Métadonnées ways_without_name={metadata.get('ways_without_name')} mais GeoJSON={unnamed_count}.")
    if out_of_bounds_coordinates:
        warnings.append(
            f"{out_of_bounds_coordinates} coordonnée(s) hors de l'enveloppe de contrôle très large "
            f"{BRAZZAVILLE_SANITY_BOUNDS}; à examiner, pas automatiquement rejetées."
        )
    if duplicate_geometries:
        warnings.append(f"{duplicate_geometries} géométrie(s) strictement identique(s) répétée(s).")
    if not highway_counts or "(absent)" in highway_counts:
        warnings.append("Certaines features n'ont pas de tag highway.")
    if coordinate_values:
        lons, lats = zip(*coordinate_values)
        extent = {"west": min(lons), "south": min(lats), "east": max(lons), "north": max(lats)}
    else:
        extent = None

    total = len(features)
    report = {
        "status": "PASS" if not errors else "FAIL",
        "input_dir": str(input_dir),
        "source": metadata.get("source"),
        "endpoint": metadata.get("endpoint"),
        "boundary": metadata.get("boundary"),
        "metrics": {
            "geojson_features": total,
            "roads_csv_rows": len(csv_rows),
            "named_segments": named_count,
            "unnamed_segments": unnamed_count,
            "unnamed_percent": round(100 * unnamed_count / total, 2) if total else 0,
            "unique_osm_ids": len(set(ids)),
            "duplicate_osm_ids": duplicate_ids,
            "invalid_geometries": invalid_geometry,
            "invalid_coordinates": invalid_coordinates,
            "out_of_sanity_bounds_coordinates": out_of_bounds_coordinates,
            "duplicate_exact_geometries": duplicate_geometries,
            "highway_tag_counts": dict(sorted(highway_counts.items())),
            "coordinate_extent": extent,
        },
        "errors": errors,
        "warnings": warnings,
        "interpretation": [
            "Les lignes sont des segments OSM (ways), pas des rues distinctes.",
            "Une voie sans nom OSM n'est pas nécessairement dépourvue de nom dans la réalité.",
            "L'enveloppe de coordonnées est un contrôle grossier, pas la limite administrative officielle.",
            "Cet audit vérifie la structure et la cohérence, pas l'exhaustivité physique de Brazzaville ni l'officialité des noms.",
        ],
    }
    (input_dir / "audit_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# Audit de collecte — Brazzaville",
        "",
        f"**Statut : {report['status']}**",
        "",
        "## Indicateurs",
        "",
        f"- Segments GeoJSON : {total}",
        f"- Segments nommés : {named_count}",
        f"- Segments sans nom : {unnamed_count} ({report['metrics']['unnamed_percent']} %)",
        f"- Identifiants OSM dupliqués : {duplicate_ids}",
        f"- Géométries invalides : {invalid_geometry}",
        f"- Coordonnées invalides : {invalid_coordinates}",
        f"- Classes highway : {json.dumps(dict(sorted(highway_counts.items())), ensure_ascii=False)}",
        f"- Emprise observée : {json.dumps(extent, ensure_ascii=False)}",
        "",
        "## Erreurs",
        "",
        *([f"- {item}" for item in errors] if errors else ["Aucune."]),
        "",
        "## Avertissements",
        "",
        *([f"- {item}" for item in warnings] if warnings else ["Aucun."]),
        "",
        "## Limites",
        "",
        *(f"- {item}" for item in report["interpretation"]),
        "",
    ]
    (input_dir / "audit_report.md").write_text("\n".join(lines), encoding="utf-8")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, required=True, help="Dossier d'une collecte existante.")
    args = parser.parse_args()
    report = audit_collection(args.input_dir)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if report.get("status") != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
