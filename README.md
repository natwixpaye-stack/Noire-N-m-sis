# POKÉMON NOIR : NÉMÉSIS — V1.4 (sources & localisation)

Fan-game Pokémon Noir (DS). **V1.4** : harmonisation de l'animation d'introduction
(Reshiram / Pokémon noir, pentagones équilibrés), langue choisie à la création de partie et
**restaurée dès la 1re image** (titre/logo localisés), 10 langues, trailer EN.

> ⚠️ Ce dépôt ne contient **aucune ROM** (ni originale ni patchée) : sources, textes,
> paramètres et outils reproductibles uniquement. ROM originale jamais touchée.
> État honnête et preuve de ce qui est fait / reste à faire : **[V1.4_STATUS.md](V1.4_STATUS.md)**.

## 10 titres localisés
EN `POKÉMON BLACK: NÉMÉSIS` · FR `POKÉMON NOIR : NÉMÉSIS` · ES `POKÉMON NEGRO: NÉMÉSIS` ·
DE `POKÉMON SCHWARZ: NÉMÉSIS` · IT `POKÉMON NERO: NÉMÉSIS` · PT-BR `POKÉMON PRETO: NÉMÉSIS` ·
JA `ポケットモンスター ブラック：ネメシス` · KO `포켓몬스터 블랙: 네메시스` ·
ZH-CN `宝可梦 黑：涅墨西斯` · PL `POKÉMON CZARNY: NÉMÉSIS`

## Structure
- `docs/` spécifications V1.4 (intro, langue persistante, localisation, graphismes, trailer EN)
- `localization/` langues/titres/UI/glossaire/couverture · `assets/logos/` 10 logos masters
- `tools/` paramètres d'animation partagés + harmonisation + validation
- `trailer/` storyboard 85 s EN, EDL, commandes FFmpeg · `reports/` tests honnêtes

## Valider (sans ROM)
```bash
python3 tools/validate_localization.py
```
