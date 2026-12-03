#!/usr/bin/env python3
"""Collect Overture Transportation segments for a bounded Brazzaville area.

This collector is intentionally separate from the OSM/Overpass collector. It
never merges names or geometries and keeps the original Overture feature
properties (including GERS IDs and source attribution) in the GeoJSON export.
"""
from __future__ import annotations

import argparse
import csv
import json
import shutil
import subprocess
import sys
import time
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
# Conservative extraction envelope only; this is NOT a legal commune boundary.
DEFAULT_BBOX = "15.10,-4.40,15.45,-4.10"
DEFAULT_BBOX_NOTE = (
    "Conservative Brazzaville-area extraction envelope; not an administrative boundary. "
    "Review coverage at the edges before treating it as commune-complete."
)
CSV_FIELDS = [
    "overture_id", "version", "subtype", "class", "subclass",
    "primary_name", "common_names", "all_names", "sources_json",
    "bbox_json", "geometry_json",
]


def parse_bbox(value: str) -> tuple[float, float, float, float]:
    """Validate Overture bbox order: west,south,east,north."""
    try:
        parts = tuple(float(part.strip()) for part in value.split(","))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("BBox must contain four numeric values.") from exc
    if len(parts) != 4:
        raise argparse.ArgumentTypeError("BBox must be west,south,east,north.")
    west, south, east, north = parts
    if not (-180 <= west < east <= 180 and -90 <= south < north <= 90):
        raise argparse.ArgumentTypeError("Invalid bbox bounds or coordinate order.")
    return west, south, east, north


def _json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def extract_names(names: Any) -> tuple[str, list[str]]:
    """Extract primary/common labels without discarding the raw names object."""
    if not isinstance(names, dict):
        return "", []
    primary = names.get("primary")
    common = names.get("common")
    variants: list[str] = []
    if isinstance(common, list):
        for item in common:
            if isinstance(item, str) and item.strip():
                variants.append(item.strip())
            elif isinstance(item, dict):
                value = item.get("value") or item.get("name")
                if isinstance(value, str) and value.strip():
                    variants.append(value.strip())
    rules = names.get("rules")
    if isinstance(rules, list):
        for item in rules:
            if isinstance(item, dict):
                value = item.get("value")
                if isinstance(value, str) and value.strip():
                    variants.append(value.strip())
    return (primary.strip() if isinstance(primary, str) else ""), sorted(set(variants))


def parse_feature_collection(payload: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Validate GeoJSON and produce loss-aware CSV rows plus unchanged features."""
    if payload.get("type") != "FeatureCollection" or not isinstance(payload.get("features"), list):
        raise ValueError("Overture output is not a GeoJSON FeatureCollection.")
    rows: list[dict[str, Any]] = []
    features: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for feature in payload["features"]:
        if not isinstance(feature, dict) or feature.get("type") != "Feature":
            raise ValueError("Invalid GeoJSON feature in Overture output.")
        props = feature.get("properties")
        if not isinstance(props, dict):
            raise ValueError("Overture feature has no properties object.")
        feature_id = props.get("id") or feature.get("id")
        if not isinstance(feature_id, str) or not feature_id.strip():
            raise ValueError("Overture feature is missing its stable id.")
        if feature_id in seen_ids:
            raise ValueError(f"Duplicate Overture feature id: {feature_id}")
        seen_ids.add(feature_id)
        geometry = feature.get("geometry")
        if not isinstance(geometry, dict) or geometry.get("type") not in {"LineString", "MultiLineString"}:
            raise ValueError(f"Unsupported or missing geometry for Overture id {feature_id}.")
        primary, variants = extract_names(props.get("names"))
        rows.append({
            "overture_id": feature_id,
            "version": props.get("version", ""),
            "subtype": props.get("subtype", ""),
            "class": props.get("class", ""),
            "subclass": props.get("subclass", ""),
            "primary_name": primary,
            "common_names": _json(variants),
            "all_names": _json(props.get("names")),
            "sources_json": _json(props.get("sources")),
            "bbox_json": _json(props.get("bbox")),
            "geometry_json": _json(geometry),
        })
        # Keep the original feature as returned; do not rewrite IDs or properties.
        features.append(feature)
    return rows, features


def run_overture_cli(bbox: str, output_path: Path) -> list[str]:
    """Invoke the official Overture Python CLI via uvx (no permanent install)."""
    uvx = shutil.which("uvx")
    if not uvx:
        raise RuntimeError(
            "uvx is not installed. Install uv (https://docs.astral.sh/uv/) "
            "then rerun this collector; no Overture data was downloaded."
        )
    command = [
        uvx, "--from", "overturemaps", "overturemaps", "download",
        f"--bbox={bbox}", "-f", "geojson", "--type=segment", "-o", str(output_path),
    ]
    completed = subprocess.run(command, check=False, capture_output=True, text=True)
    if completed.returncode:
        detail = (completed.stderr or completed.stdout).strip()
        raise RuntimeError(f"Overture CLI failed ({completed.returncode}): {detail}")
    if not output_path.is_file():
        raise RuntimeError("Overture CLI reported success but did not create its output file.")
    return command


def write_outputs(
    rows: list[dict[str, Any]],
    features: list[dict[str, Any]],
    raw_geojson: Path,
    output_dir: Path,
    bbox: str,
    command: list[str],
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    existing = [path for path in output_dir.iterdir() if path != raw_geojson]
    if existing:
        raise FileExistsError(f"Refusing to overwrite non-empty output directory: {output_dir}")
    roads_dir = output_dir / "roads"
    roads_dir.mkdir(parents=True)
    # Preserve the exact downloaded GeoJSON bytes as a raw-source artifact.
    raw_target = roads_dir / "overture_segments_raw.geojson"
    shutil.copy2(raw_geojson, raw_target)
    normalized = {
        "type": "FeatureCollection",
        "name": "Overture Transportation segments (raw features preserved)",
        "features": features,
    }
    (roads_dir / "overture_segments.geojson").write_text(
        json.dumps(normalized, ensure_ascii=False), encoding="utf-8"
    )
    with (roads_dir / "overture_segments.csv").open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    named = [row for row in rows if row["primary_name"] or row["common_names"] != "[]"]
    with (output_dir / "overture_named_segments_review.csv").open(
        "w", newline="", encoding="utf-8-sig"
    ) as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(named)

    metadata = {
        "source": "Overture Maps Transportation",
        "theme": "transportation",
        "type": "segment",
        "bbox_wsen": bbox,
        "bbox_note": DEFAULT_BBOX_NOTE,
        "retrieved_unix": int(time.time()),
        "retrieved_utc": datetime.now(timezone.utc).isoformat(),
        "feature_count": len(features),
        "named_feature_count": len(named),
        "unique_feature_ids": len({row["overture_id"] for row in rows}),
        "release": "Latest release selected by the official Overture CLI via STAC at run time; see raw metadata/source fields.",
        "command": command,
        "attribution": "Per-feature Overture sources[] are preserved in the GeoJSON and sources_json CSV field.",
        "independence_warning": (
            "Overture incorporates OpenStreetMap and other sources. A match with OSM is not "
            "independent corroboration; do not auto-merge names or geometries."
        ),
        "matching": "Not performed by this collector. Overture and OSM datasets remain separate.",
    }
    (roads_dir / "source_metadata.json").write_text(
        json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bbox", default=DEFAULT_BBOX, type=parse_bbox,
                        help="west,south,east,north; defaults to a conservative Brazzaville-area envelope.")
    parser.add_argument("--output-dir", type=Path, default=None,
                        help="Dedicated empty output directory; never overwrites existing files.")
    args = parser.parse_args()
    bbox = ",".join(str(value) for value in args.bbox)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S_%fZ")
    output_dir = args.output_dir or ROOT / "data" / "overture_runs" / stamp
    if output_dir.exists() and any(output_dir.iterdir()):
        raise SystemExit(f"Refusing to overwrite non-empty output directory: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"Collecting Overture Transportation segments for bbox {bbox}…")
    # Keep the CLI's temporary download outside the final output directory.
    # The CLI may create parent directories/files itself; isolating staging avoids
    # confusing those temporary files with user data protected by overwrite checks.
    with tempfile.TemporaryDirectory(prefix="overture-brazzaville-") as staging:
        raw_path = Path(staging) / "overture_download.geojson"
        command = run_overture_cli(bbox, raw_path)
        payload = json.loads(raw_path.read_text(encoding="utf-8"))
        rows, features = parse_feature_collection(payload)
        if not features:
            raise ValueError("Overture returned zero segment features for this bbox.")
        write_outputs(rows, features, raw_path, output_dir, bbox, command)
    print(f"Done: {len(features)} Overture segments; {len([r for r in rows if r['primary_name'] or r['common_names'] != '[]'])} named.")
    print(f"Output: {output_dir}")


if __name__ == "__main__":
    main()
