# Parties 3–4 — 10 langues, titres localisés, traduction intégrale

## Titres (verrouillés dans `localization/titles.json`)
EN `POKÉMON BLACK: NÉMÉSIS` · FR `POKÉMON NOIR : NÉMÉSIS` · ES `POKÉMON NEGRO: NÉMÉSIS` ·
DE `POKÉMON SCHWARZ: NÉMÉSIS` · IT `POKÉMON NERO: NÉMÉSIS` · PT-BR `POKÉMON PRETO: NÉMÉSIS` ·
JA `ポケットモンスター ブラック：ネメシス` · KO `포켓몬스터 블랙: 네메시스` ·
ZH-CN `宝可梦 黑：涅墨西斯` · PL `POKÉMON CZARNY: NÉMÉSIS`.
NÉMÉSIS garde son identité (translittéré JA ネメシス / KO 네메시스 / ZH 涅墨西斯, jamais traduit).
Le test `tools/validate_localization.py` échoue si EN contient « NOIR ».

## Logos
`assets/logos/logo_<code>.svg` : même composition/pentagones/typographie, seul le texte change.
Masters vectoriels à rasteriser en NCGR 256 px (palettes 15-bit DS) dans l'overlay titre —
ne pas prétendre qu'ils sont déjà dans la ROM.

## Polices / glyphes (à ajouter selon script, ne pas rétrécir la police)
Latin étendu (ES/DE/IT/PT/PL) : accents + ł,ż,ź,ń,ś,ć,ő… · JA kana+kanji du titre ·
KO Hangul syllabique · ZH-CN hanzi du titre/glossaire. Boîtes de dialogue : reformuler
plutôt que tronquer ; vérifier longueurs DE/RU-style (DE souvent +30 %).

## État honnête de traduction (voir localization/translation_coverage.json)
- ✅ UI/titre/boot/difficulté/langue : 16 clés × 10 langues, vérifiées par test.
- ✅ Glossaire narratif verrouillé (Grand Silence, Cercle, Reflet, Témoin, Écho, Némésis).
- ⏳ Dialogues histoire, Pokédex, objets/attaques/talents : **en attente d'extraction des textes V1.3**
  (le ZIP Drive 7,5 Go n'est pas dans ce repo). Ne pas cocher « Coming Soon » comme terminé.
  Pipeline : extraire les scripts → remplir `localization/story/*.json` par clé → appliquer
  glossaire + noms officiels localisés Pokémon → valider longueurs → relecture native par langue.
- Priorité d'exécution : EN 100 % d'abord, puis ES/DE/IT/PT-BR, puis JA/KO/ZH-CN/PL (relecture native).
