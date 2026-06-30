#!/usr/bin/env python3
"""
Masala Skill — Quality Check Script
Validates a generated SKILL.md against the 6-point standard.

Usage:
    python3 scripts/quality_check.py examples/masala-magic/SKILL.md
    python3 scripts/quality_check.py examples/fun-facts/SKILL.md
"""

import sys
import re
from pathlib import Path


def check_skill(filepath: str) -> dict:
    path = Path(filepath)
    if not path.exists():
        return {"error": f"File not found: {filepath}"}

    content = path.read_text(encoding="utf-8")
    results = {}

    # --- Check 1: Minimum wonder facts (≥3) ---
    # Count ## headings inside Core Wonder Facts section
    wonder_section = re.search(
        r"## Core Wonder Facts(.*?)(?=\n## )", content, re.DOTALL
    )
    if wonder_section:
        facts = re.findall(r"^### \d+\.", wonder_section.group(1), re.MULTILINE)
        results["wonder_facts"] = {
            "count": len(facts),
            "pass": len(facts) >= 3,
            "note": f"Found {len(facts)} wonder facts (minimum: 3)",
        }
    else:
        results["wonder_facts"] = {
            "count": 0,
            "pass": False,
            "note": "No 'Core Wonder Facts' section found",
        }

    # --- Check 2: Mechanism presence ---
    # Look for mechanism keywords in the wonder facts section
    mechanism_words = ["because", "mechanism", "compound", "receptor", "binds", "molecule", "enzyme", "why"]
    if wonder_section:
        section_text = wonder_section.group(1).lower()
        mechanism_hits = sum(section_text.count(word) for word in mechanism_words)
        results["mechanism_presence"] = {
            "hits": mechanism_hits,
            "pass": mechanism_hits >= 3,
            "note": f"Found {mechanism_hits} mechanism signal words in wonder facts (minimum: 3)",
        }
    else:
        results["mechanism_presence"] = {"pass": False, "note": "No wonder facts section"}

    # --- Check 3: Cross-domain connection present ---
    has_bridge = "## The Unexpected Bridge" in content or "Unexpected Bridge" in content
    results["unexpected_bridge"] = {
        "pass": has_bridge,
        "note": "Unexpected Bridge section found" if has_bridge else "Missing 'Unexpected Bridge' section",
    }

    # --- Check 4: Honest Limits section present ---
    has_limits = "## Honest Limits" in content or "Honest Limits" in content
    results["honest_limits"] = {
        "pass": has_limits,
        "note": "Honest Limits section found" if has_limits else "Missing 'Honest Limits' section",
    }

    # --- Check 5: No bare numeric claims (numbers without source markers) ---
    # Look for sentences with numbers that lack a *Source: marker nearby
    paragraphs = content.split("\n\n")
    suspicious = []
    for para in paragraphs:
        if re.search(r'\d{4,}', para):  # 4+ digit number
            if "*Source:" not in para and "*source:" not in para.lower():
                if para.strip().startswith("###") or para.strip().startswith("##"):
                    continue  # headers are fine
                if len(para.strip()) > 50:
                    suspicious.append(para.strip()[:80] + "...")
    results["numeric_claims"] = {
        "suspicious_count": len(suspicious),
        "pass": len(suspicious) <= 3,  # allow some tolerance for inline numbers
        "note": f"Found {len(suspicious)} paragraphs with large numbers but no source marker nearby",
        "samples": suspicious[:2] if suspicious else [],
    }

    # --- Check 6: Sources section populated ---
    sources_section = re.search(r"## Sources(.*?)(?=\n## |\Z)", content, re.DOTALL)
    if sources_section:
        source_lines = [
            line.strip() for line in sources_section.group(1).split("\n")
            if line.strip() and re.match(r"^\d+\.", line.strip())
        ]
        results["sources"] = {
            "count": len(source_lines),
            "pass": len(source_lines) >= 3,
            "note": f"Found {len(source_lines)} numbered sources (minimum: 3)",
        }
    else:
        results["sources"] = {
            "count": 0,
            "pass": False,
            "note": "No 'Sources' section found",
        }

    return results


def print_report(filepath: str, results: dict):
    print(f"\n{'='*60}")
    print(f"  MASALA SKILL — QUALITY CHECK")
    print(f"  File: {filepath}")
    print(f"{'='*60}\n")

    if "error" in results:
        print(f"  ❌ ERROR: {results['error']}\n")
        return

    checks = [
        ("wonder_facts",       "Wonder Facts (≥3)"),
        ("mechanism_presence", "Mechanism Explanations"),
        ("unexpected_bridge",  "Unexpected Bridge"),
        ("honest_limits",      "Honest Limits"),
        ("numeric_claims",     "Numeric Claim Safety"),
        ("sources",            "Sources (≥3)"),
    ]

    passed = 0
    for key, label in checks:
        result = results.get(key, {})
        status = "✅ PASS" if result.get("pass") else "❌ FAIL"
        note = result.get("note", "")
        print(f"  {status}  {label}")
        print(f"           {note}")
        if result.get("samples"):
            for s in result["samples"]:
                print(f"           ↳ {s}")
        print()
        if result.get("pass"):
            passed += 1

    print(f"{'='*60}")
    print(f"  RESULT: {passed}/6 checks passed")
    if passed == 6:
        print(f"  🎉 Skill is ready to publish.")
    elif passed >= 4:
        print(f"  ⚠️  Skill needs minor fixes before publishing.")
    else:
        print(f"  🚫 Skill needs significant work.")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/quality_check.py <path_to_SKILL.md>")
        print("Example: python3 scripts/quality_check.py examples/masala-magic/SKILL.md")
        sys.exit(1)

    target = sys.argv[1]
    results = check_skill(target)
    print_report(target, results)
