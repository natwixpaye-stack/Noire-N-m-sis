# Partie 1 — Harmonisation complète de l'animation d'introduction (V1.4)

## Diagnostic (à confirmer sur frames extraites V1.3 — voir §Vérification)
Les deux séquences (Reshiram / Pokémon noir de Némésis) ne partagent pas le même code de fond :
2 vitesses de scroll, 2 boucles, pentagones haut statiques en palette fixe vs bas animés.
Résultat rapporté en V1.3 : un fond quasi figé, l'autre excessif, haut délavé / bas trop visible.

## Correction à la source (pas une simple palette)
- **Un seul fichier de paramètres** : `tools/title_animation_params.json`, lu par les DEUX séquences.
  Même `bg_scroll` (−0.1875, +0.125 px/frame), même boucle 1024 frames / 17,07 s à 60 fps,
  texture 256×256 tuilable (période divisible → aucun saut de boucle), offsets en 1/16 px fixe.
- **Pentagones** : même plage d'opacité [0.42–0.62] haut et bas, écart de luminance ≤5 %,
  pulse de luminosité 480 frames **en phase identique** sur les 4 combinaisons
  (écran haut/bas × Reshiram/noir). Le haut n'est plus figé : circulation lumineuse discrète.
  Outil : `tools/harmonize_title_background.py --check` (mesure) puis correction par gain ligne lissé.
- **Titre** : fondu ease-out 45 frames synchronisé sur la phase 0 du pulse pentagones,
  un seul balayage lumineux de 24 frames pendant le fondu, puis stable. Lisibilité conservée.
- **Sprites/modèles Reshiram et Pokémon noir : inchangés** (framing caméra, bob ±2 px / 240 frames
  commun). Seules teintes autorisées à différer : chaude (Reshiram) vs froide (noir), luminance ±5 %.

## Branchement ROM (sans adresse inventée)
Extraire l'overlay titre V1.3, localiser les 2 appels de scroll de fond ; les remplacer par
l pasada commune ci-dessus. **Ne pas deviner d'offset** : relever l'adresse réelle dans l'overlay
extrait et la consigner dans `reports/ROM_OVERRIDES.md` lors de l'extraction.

## Vérification obligatoire (NON faite dans ce dépôt — ROM absente, voir STATUS)
1. Exporter les frames PNG des deux séquences (début / milieu / fin / boucle).
2. `harmonize_title_background.py --check` avant/après : delta haut/bas ≤5 %.
3. Captures melonDS synchronisées t=0/2/5/10 s des deux séquences + vidéo de chacune.
4. Contrôle image-par-image : offset frame N == frame N+1024 (mod 256), aucun scintillement.
5. Tester la ROM patchée V1.4 finale dans melonDS (titre FR + EN + JA).
