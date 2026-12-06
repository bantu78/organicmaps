#!/usr/bin/env python3
"""Convert the 104-entry OSM review CSV into a non-publishable segment registry queue.

No candidate is validated here. Entries without a canonical street_id are kept
in a separate identity-resolution queue rather than being assigned invented IDs.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEGMENT_FIELDS = [
    "segment_id", "street_id", "sequence", "osm_way_id", "geometry_status",
    "review_status", "geometry_source", "geometry_evidence_id",
    "geometry_reviewed_by", "geometry_reviewed_on", "notes",
]
UNRESOLVED_FIELDS = ["entry_id", "canonical_name", "osm_way_id", "reason"]


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {"entry_id", "canonical_name", "street_id", "osm_way_ids"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{path}: missing columns: {', '.join(sorted(missing))}")
        return list(reader)


def write_rows(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def build_candidate_registry(
    review_csv: Path, streets_csv: Path
) -> tuple[list[dict[str, str]], list[dict[str, str]], dict[str, int]]:
    review_rows = read_rows(review_csv)
    with streets_csv.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or "street_id" not in reader.fieldnames:
            raise ValueError(f"{streets_csv}: missing street_id column")
        known_streets = {
            row["street_id"].strip()
            for row in reader
            if row.get("street_id", "").strip()
        }

    segments: list[dict[str, str]] = []
    unresolved: list[dict[str, str]] = []
    seen_ways: set[str] = set()
    seen_entries: set[str] = set()
    streets_with_candidates: set[str] = set()
    entries_with_candidates: set[str] = set()

    for row in review_rows:
        entry_id = row["entry_id"].strip()
        name = row["canonical_name"].strip()
        street_id = row["street_id"].strip()
        if not entry_id or not name:
            raise ValueError("Every review row must have entry_id and canonical_name")
        if entry_id in seen_entries:
            raise ValueError(f"Duplicate inventory entry: {entry_id}")
        seen_entries.add(entry_id)
        way_ids = [value.strip() for value in row["osm_way_ids"].split(";") if value.strip()]
        for sequence, way_id in enumerate(way_ids, start=1):
            if not way_id.isdigit():
                raise ValueError(f"{entry_id}: non-numeric OSM way ID {way_id!r}")
            if way_id in seen_ways:
                raise ValueError(f"OSM way {way_id} is assigned more than once")
            seen_ways.add(way_id)
            if not street_id or street_id not in known_streets:
                unresolved.append({
                    "entry_id": entry_id,
                    "canonical_name": name,
                    "osm_way_id": way_id,
                    "reason": "missing_or_unknown_master_street_id",
                })
                continue
            segments.append({
                "segment_id": f"SEG-{entry_id}-{way_id}",
                "street_id": street_id,
                "sequence": str(sequence),
                "osm_way_id": way_id,
                "geometry_status": "candidate",
                "review_status": "pending",
                "geometry_source": "OpenStreetMap Overpass review extract; clipped to relation 16357198 discovery mask",
                "geometry_evidence_id": "",
                "geometry_reviewed_by": "",
                "geometry_reviewed_on": "",
                "notes": (
                    f"{entry_id} — {name}. Candidate only; clipped to an unverified OSM search mask, "
                    "not the legal Poto-Poto boundary. Verify original uncut way, locality, continuity "
                    "and geometry evidence before any promotion."
                ),
            })
            streets_with_candidates.add(street_id)
            entries_with_candidates.add(entry_id)

    counts = {
        "inventory_entries": len(review_rows),
        "entries_with_osm_candidates": sum(
            1 for row in review_rows if row["osm_way_ids"].strip()
        ),
        "candidate_way_ids_total": len(seen_ways),
        "candidate_segments_linked_to_master": len(segments),
        "linked_inventory_entries": len(entries_with_candidates),
        "linked_master_streets": len(streets_with_candidates),
        "unresolved_identity_way_ids": len(unresolved),
    }
    return segments, unresolved, counts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--review-csv", type=Path, required=True)
    parser.add_argument("--streets", type=Path, default=ROOT / "data/registry/streets.csv")
    parser.add_argument("--segments-output", type=Path, required=True)
    parser.add_argument("--unresolved-output", type=Path, required=True)
    parser.add_argument("--summary-output", type=Path)
    args = parser.parse_args()
    try:
        segments, unresolved, counts = build_candidate_registry(args.review_csv, args.streets)
        write_rows(args.segments_output, SEGMENT_FIELDS, segments)
        write_rows(args.unresolved_output, UNRESOLVED_FIELDS, unresolved)
        if args.summary_output:
            args.summary_output.parent.mkdir(parents=True, exist_ok=True)
            args.summary_output.write_text(
                json.dumps(counts, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
    except (OSError, ValueError) as error:
        print(f"Candidate segment registry build failed: {error}", file=sys.stderr)
        return 2
    print("Candidate segment registry:", json.dumps(counts, ensure_ascii=False, sort_keys=True))
    print("All generated rows remain candidate/pending; none are publishable.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
