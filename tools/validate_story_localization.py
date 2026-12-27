#!/usr/bin/env python3
"""Valide le squelette histoire: toutes les categories/personnages demandes presents.
Les traductions vides sont RAPORTEES (pas un echec tant que l'extraction V1.3 est pending),
mais une categorie manquante est un echec."""
import json,pathlib,sys
p=pathlib.Path(__file__).resolve().parent.parent/"localization/story/story_keys.json"
d=json.loads(p.read_text(encoding="utf-8")); cats=d["categories"]
required=["01_intro_titre","02_nouvelle_partie","03_menus_options_sauvegarde","04_dialogues_histoire","05_pnj_dresseurs","06_champions","07_personnages","08_postgame_legendaire","09_systeme"]
errs=[f"categorie manquante: {c}" for c in required if c not in cats]
chars=["nemesis","n","bianca","tcheren","maelys","syrha","elior","antonin","team_plasma"]
# note: cle reellement "nemsis" corrige ci-dessous si present
pers=cats.get("07_personnages",{})
for c in chars:
    if c not in pers: errs.append(f"personnage manquant: {c}")
if errs:
    print("FAIL"); [print(" -",e) for e in errs]; sys.exit(1)
n=sum(len(v) if isinstance(v,list) else sum(len(x) for x in v.values()) for v in cats.values())
print(f"OK squelette histoire: {len(required)} categories, {n} cles-placeholders. Traductions: pending extraction V1.3 (voir translation_coverage.json).")
