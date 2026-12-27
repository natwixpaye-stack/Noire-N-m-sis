#!/usr/bin/env python3
"""Valide localization/*.json : 10 langues, clés UI complètes, EN sans 'NOIR', FR avec NOIR."""
import json, pathlib, sys
root=pathlib.Path(__file__).resolve().parent.parent/"localization"
langs=json.loads((root/"languages.json").read_text(encoding="utf-8"))["languages"]
codes=[l["code"] for l in langs]; errors=[]
if len(codes)!=10: errors.append(f"10 langues attendues, {len(codes)} trouvées")
if len(set(codes))!=10: errors.append("codes langue dupliqués")
titles={l["code"]:l["title"] for l in langs}
if "BLACK" not in titles.get("en",""): errors.append("EN: titre doit contenir BLACK")
if "NOIR" in titles.get("en",""): errors.append("EN: 'NOIR' interdit (bug V1.3 corrigé)")
if "NOIR" not in titles.get("fr",""): errors.append("FR: titre doit contenir NOIR")
ui=json.loads((root/"ui_strings.json").read_text(encoding="utf-8"))
for key,vals in ui.items():
    for c in codes:
        if c not in vals or not vals[c].strip(): errors.append(f"ui.{key} manquant: {c}")
    if "NOIR" in vals.get("en",""): errors.append(f"ui.{key}.en contient NOIR")
g=json.loads((root/"glossary.json").read_text(encoding="utf-8"))
for term in g["terms"]:
    for c in codes:
        if c not in term: errors.append(f"glossary {term.get('fr')} manquant: {c}")
if errors:
    print("FAIL"); [print(" -",e) for e in errors]; sys.exit(1)
print(f"OK: {len(codes)} langues, {len(ui)} clés UI x10, glossaire {len(g['terms'])} termes, titres vérifiés (BLACK/NOIR).")
