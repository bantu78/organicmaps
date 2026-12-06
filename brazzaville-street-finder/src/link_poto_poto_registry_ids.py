#!/usr/bin/env python3
"""Create a conservative crosswalk from the 104 Poto-Poto entries to StreetFinder IDs."""
from __future__ import annotations
import argparse
import csv
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = [
    "entry_id", "observed_name", "canonical_name", "street_id",
    "matched_master_name", "master_identity_status", "match_status",
    "candidate_street_ids", "geometry_status", "map_status", "notes",
]


def normalize_name(value: str) -> str:
    ascii_value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]", "", ascii_value.casefold())


def build_crosswalk(inventory_rows: list[dict[str, str]], master_rows: list[dict[str, str]]) -> list[dict[str, str]]:
    by_name: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in master_rows:
        name = (row.get("name") or "").strip()
        street_id = (row.get("street_id") or "").strip()
        if name and street_id:
            by_name[normalize_name(name)].append(row)

    output = []
    seen_entries = set()
    for item in inventory_rows:
        entry_id = (item.get("entry_id") or "").strip()
        canonical = (item.get("canonical_name") or "").strip()
        if not entry_id or not canonical:
            raise ValueError("Every inventory row must have entry_id and canonical_name.")
        if entry_id in seen_entries:
            raise ValueError(f"Duplicate inventory entry_id: {entry_id}")
        seen_entries.add(entry_id)
        hits = by_name.get(normalize_name(canonical), [])
        record = {
            "entry_id": entry_id,
            "observed_name": (item.get("observed_name") or "").strip(),
            "canonical_name": canonical,
            "street_id": "",
            "matched_master_name": "",
            "master_identity_status": "",
            "match_status": "",
            "candidate_street_ids": "",
            "geometry_status": "missing",
            "map_status": "not_map_ready",
            "notes": "",
        }
        if len(hits) == 1:
            hit = hits[0]
            record.update({
                "street_id": hit["street_id"].strip(),
                "matched_master_name": hit["name"].strip(),
                "master_identity_status": (hit.get("identity_status") or "").strip(),
                "match_status": "exact_unique_name_match",
                "notes": (
                    "Correspondance exacte et unique sur le nom normalisé. Ce lien ne confirme "
                    "ni la localité administrative ni la géométrie et ne modifie pas le statut d'identité."
                ),
            })
        elif len(hits) > 1:
            record.update({
                "match_status": "ambiguous_duplicate_master_name",
                "candidate_street_ids": ";".join(sorted({h["street_id"].strip() for h in hits})),
                "notes": (
                    "Plusieurs identités du registre principal portent ce même nom. Résolution "
                    "manuelle requise; aucun street_id n'est attribué automatiquement."
                ),
            })
        else:
            record.update({
                "match_status": "no_exact_name_match",
                "notes": (
                    "Aucune correspondance exacte. Examiner alias, variantes orthographiques, "
                    "référence historique ou identité distincte; aucune fusion automatique."
                ),
            })
        output.append(record)
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", type=Path, default=ROOT / "data/registry/poto_poto_map_inventory.csv")
    parser.add_argument("--master", type=Path, default=ROOT / "data/registry/streets.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "data/registry/poto_poto_inventory_street_id_crosswalk.csv")
    args = parser.parse_args()
    with args.inventory.open(encoding="utf-8-sig", newline="") as handle:
        inventory = list(csv.DictReader(handle))
    with args.master.open(encoding="utf-8-sig", newline="") as handle:
        master = list(csv.DictReader(handle))
    rows = build_crosswalk(inventory, master)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    counts = {}
    for row in rows:
        counts[row["match_status"]] = counts.get(row["match_status"], 0) + 1
    print(f"Processed {len(rows)} inventory entries: {counts}")
    print("All rows remain geometry_status=missing and map_status=not_map_ready.")


if __name__ == "__main__":
    main()
