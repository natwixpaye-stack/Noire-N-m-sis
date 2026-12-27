# Partie 6 — Trailer officiel EN (75–90 s + 20–30 s + verticale)

Titre unique : **POKÉMON BLACK: NÉMÉSIS**. Aucune version multilingue, aucun gameplay inventé :
plans jouables capturés en melonDS ; plans générés uniquement en intro/transitions/logo,
visuellement distincts. Ne pas révéler Kyurem/fins secrètes au-delà des images déjà publiques V1.3.

## Storyboard principal (85 s) — EN proofread
| Temps | Image (capture réelle requise) | Texte EN à l'écran |
|---|---|---|
| 0–8 s | Noir → pentagones → logo animé EN | POKÉMON BLACK: NÉMÉSIS |
| 8–20 s | Ville d'ouverture, départ du joueur | Every choice casts a shadow. |
| 20–35 s | Routes, forêts, grottes ; eau/végétation animées | Unova is changing. |
| 35–50 s | Champions, combats (double/triple), Mega/Gigamax si présents en jeu | Two legends. One truth. |
| 50–65 s | N, Team Plasma (sans spoiler), fabuleux/Ultra-Chimères jouables | Face what was hidden. |
| 65–78 s | Reshiram puis Pokémon noir de Némésis (intro harmonisée V1.4) | Némésis is coming. |
| 78–85 s | Logo final, fondu lent | Your legend begins in 2026. / Coming soon |
Montage : rythme musical mystérieux→épique, zooms/ralentis sur captures réelles, transitions
synchronisées aux beats, colorimétrie unique, sound design sobre. Outils : FFmpeg (rendu),
projet éditable = `trailer/edit_decision_list.csv` + script ci-dessous.

## Musique (24 pistes jeu — écoute PENDING, sources absentes du repo)
Choisir 1 thème principal (montée émotionnelle) + 1 motif mystérieux d'ouverture parmi les 24 ;
si aucune ne porte 85 s, composer une piste originale CC0/maison et le documenter.
Respect droits : ne pas embarquer d'OST Nintendo sans licence ; préférer les pistes du hack
si l'auteur les a créées pour le projet, sinon composition originale.

## Versions
- Principale 85 s 1920×1080 · Courte 25 s (0–8 + 50–65 + logo) 1920×1080 ·
  Verticale 9:16 (recadrage centre-safe, texte EN dans le tiers central).
- Rendu **non généré ici** : aucune capture V1.3 accessible (ZIP 7,5 Go hors repo).
  Commandes FFmpeg prêtes dans `trailer/render_commands.sh` (à lancer après captures melonDS).
