#!/usr/bin/env python3
"""Read-only first-screen Android UI and crash audit for NZELA CI."""
from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

FORBIDDEN_VISIBLE_TEXT = (
    "application organic map est gratuit pour tous le monde",
    "soutenir nzela",
    "name this street",
    "donate to support the development",
)

CRASH_PATTERNS = (
    r"FATAL EXCEPTION",
    r"Fatal signal \d+",
    r"Process: app\\.organicmaps\\.web",
)


def normalized(value: str) -> str:
    return re.sub(r"\\s+", " ", value.casefold()).strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--xml", required=True)
    parser.add_argument("--logcat", required=True)
    parser.add_argument("--report", required=True)
    args = parser.parse_args()

    xml_path, log_path = Path(args.xml), Path(args.logcat)
    issues: list[str] = []
    visible_text: list[str] = []

    if not xml_path.exists() or xml_path.stat().st_size == 0:
        issues.append("Impossible de récupérer l'arbre UI Android (écran non inspectable).")
    else:
        try:
            root = ET.parse(xml_path).getroot()
            for node in root.iter():
                text = node.attrib.get("text", "").strip()
                desc = node.attrib.get("content-desc", "").strip()
                if text:
                    visible_text.append(text)
                if desc:
                    visible_text.append(desc)
        except ET.ParseError as exc:
            issues.append(f"XML UI invalide : {exc}")

    all_visible = normalized(" | ".join(visible_text))
    for phrase in FORBIDDEN_VISIBLE_TEXT:
        if normalized(phrase) in all_visible:
            issues.append(f"Texte interdit encore visible : « {phrase} »")

    log = log_path.read_text(encoding="utf-8", errors="replace") if log_path.exists() else ""
    for pattern in CRASH_PATTERNS:
        if re.search(pattern, log, re.IGNORECASE):
            issues.append(f"Crash Android détecté dans logcat : {pattern}")

    lines = [
        "# Rapport QA Android NZELA",
        "",
        "- Type : smoke test de démarrage sur émulateur Android.",
        "- Contrôles : installation, lancement, capture écran, arbre UI, textes indésirables visibles et crashs.",
        "- Limite : ce premier passage inspecte l'écran affiché au démarrage ; il ne prétend pas avoir parcouru tous les menus ni validé les formulaires.",
        "",
        "## Résultat",
        "",
        "ÉCHEC" if issues else "Aucun problème détecté sur les contrôles exécutés.",
        "",
        "## Éléments UI visibles",
        "",
    ]
    lines.extend(f"- {item}" for item in visible_text[:100] or ["Aucun texte récupéré."])
    lines += ["", "## Anomalies", ""]
    lines.extend(f"- {issue}" for issue in issues) if issues else lines.append("- Aucune anomalie détectée.")
    Path(args.report).write_text("\\n".join(lines) + "\\n", encoding="utf-8")
    print("\\n".join(lines))
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
