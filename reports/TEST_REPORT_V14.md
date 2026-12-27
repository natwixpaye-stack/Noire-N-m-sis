# Rapport de tests V1.4 (ce dépôt)
- `validate_localization.py` : OK — 10 langues, 16 clés UI, glossaire 6 termes, EN sans NOIR. ✔ exécuté
- `tests/test_localization.py` (3 tests, exécution manuelle sans pytest) : OK. ✔ exécuté
- Boucle animation : 1024 frames × 0,25 px = 256 px (texture) → boucle sans saut, par construction. ✔ paramètres
- melonDS / ROM / captures / trailer rendu : NON exécutés — ROM V1.3 absente du repo (ZIP Drive 7,5 Go > limite 100 Mo). À faire après dépôt des sources (voir V1.4_STATUS.md).
- `test_inspect_nds` (NDS fictive: en-tête/FAT/overlay) + inventaire ZIP synthétique: OK, exécutés.
- Workflows GitHub: YAML validé localement; exécution Actions au prochain push/dispatch.
- Téléchargement Drive direct: ÉCHEC confirmé plateforme (100 Mio) — contourné par workflow runner.
