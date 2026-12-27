# Partie 5 — Refonte graphique générale (périmètre V1.4, DS native)

Contrainte assumée : ROM DS 256×192 par écran, palettes/tuiles limitées. L'upscaling émulateur
(melonDS) est un rendu, pas une ROM 4K. Aucune reconstruction de cartes/mécaniques.

## Priorités (ne pas refaire ce qui fonctionne)
- **P0 Titre/intro** : cf. 01_ANIMATION_INTRODUCTION.md (scroll commun, pentagones, fondu titre).
- **P1 Écrans inachevés V1.3** : PC, Carte, Boutiques, écran de capture, interfaces —
  audit tile par tile : alignement, ombres portées cohérentes (direction unique), contrastes UI.
- **P2 Overworld** : eau animée (tuile 2 frames en boucle synchronisée), végétation (sway 2 frames
  ≤1 px, jamais désordonné), bâtiments/intérieurs (profondeur par palette, pas de surcharge),
  grottes/forêts (luminosité homogène par zone).
- **P3 Combats/cinématiques/personnages** : vérifier les sprites existants avant tout remplacement ;
  ne pas dégrader les modèles Reshiram/noir ni les animations caméra qui fonctionnent.

## Méthode par zone
Capture melonDS avant → retouche palette/tuiles → capture après à position/heure identiques →
comparaison dans `reports/` quand la ROM de base sera accessible. Tout asset neuf reste ≤ limites DS
(256 couleurs/écran, tuiles 8×8) et est documenté (source, licence, palettes).
