# Dépôt des sources V1.3 — pourquoi le workflow GitHub contourne la limite

Limite constatée (27/12/2026) : le connecteur Drive de l'agent refuse tout fichier >100 Mio
(erreur `file_transfer_failed` sur le ZIP de 7 568 563 730 octets) et le sandbox ne peut pas
télécharger depuis drive.google.com. Demander « oublie la limite » ne change pas la plateforme.

**Solution retenue — travailler sur GitHub, comme demandé :**
1. **Workflow `inspect-v13-drive.yml`** (manuel, `workflow_dispatch`, ID Drive pré-rempli) :
   le runner GitHub télécharge le ZIP, produit `reports/v13_inventory.json` (métadonnées +
   SHA-256 des seules sources texte ≤5 Mio) et les en-têtes NDS (`tools/inspect_nds.py`),
   puis **supprime ZIP et ROM du runner** — l'artefact ne contient jamais la ROM.
   Lancer : onglet Actions → « Inspecter le ZIP V1.3 Drive » → Run workflow.
2. **CI `ci.yml`** : valide localisation, squelette histoire et tests à chaque push/PR.
3. Alternative manuelle : `scripts/split_bundle.sh bundle.zip out/` (volumes 90 Mio + SHA256)
   à déposer sur Drive, ou pousser les **textes extraits** (pas la ROM) dans une branche.

Une fois l'inventaire en artefact : remplir `localization/story/story_keys.json` (fr_source réel),
traduire EN d'abord puis les 9 langues avec le glossaire, brancher l'animation sur les overlays
réels relevés dans l'en-tête, captures melonDS, trailer, patch `.xdelta` reproductible + SHA-256.
