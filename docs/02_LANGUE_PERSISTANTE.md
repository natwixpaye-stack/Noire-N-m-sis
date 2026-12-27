# Partie 2 — Langue persistante dès la 1re image

## Flux obligatoire (Nouvelle partie)
Écran-titre (langue restaurée ou FR par défaut) → « Nouvelle partie » → **choix langue**
(`ui.choose_language`, 10 langues) → confirmation → difficulté **dans la langue choisie**
→ aventure. La langue est écrite dans la sauvegarde dès la création.

## Persistance avant le titre (point critique V1.4)
Ordre de démarrage imposé — aucun rendu avant l'étape 2 :
1. Boot ROM → lire le champ langue persistant.
2. **Restaurer la langue AVANT tout rendu** : logo/titre localisé, animations Reshiram/noir,
   menus, chargements utilisent déjà cette langue. Jamais de flash FR→EN.
3. Afficher l'écran-titre localisé (`localization/titles.json` + `assets/logos/logo_<code>.svg` rasterisé).
4. Charger la sauvegarde (qui contient la même langue ; cohérence vérifiée, la sauvegarde fait foi
   si elle est plus récente — consigner la règle choisie dans l'overlay).
- **Fallback anciennes sauvegardes V1.3 sans champ langue : FR** (`default_fallback: fr`), aucune
  progression perdue. Le champ est ajouté/mis à jour à la prochaine sauvegarde.
- **Changement en Options** : met à jour textes + titre/logo, écrit dans la sauvegarde,
  appliqué immédiatement aux menus et dès le prochain lancement au titre.
```c
// Pseudocode overlay (adresses réelles à relever à l'extraction, ne pas inventer)
u8 LoadPersistedLanguage_Early(void){ u8 l=save_read(LANG_OFFSET); return l<10?l:LANG_FR; }
void Boot(void){ g_lang=LoadPersistedLanguage_Early(); ApplyLanguageBeforeTitle(g_lang); TitleScreen(g_lang); }
void OnNewGameLanguageChosen(u8 l){ g_lang=l; save_write(LANG_OFFSET,l); ShowDifficulty(g_lang); }
void OnOptionsLanguageChanged(u8 l){ g_lang=l; save_write(LANG_OFFSET,l); RefreshTextsAndTitleLogo(l); }
```
## Emplacement de stockage
Réutiliser le bloc de sauvegarde existant V1.3 (qui conserve déjà la langue selon le brief) ;
si les 10 langues ne tiennent pas dans l'ancien codage 2 langues, migrer le champ vers un
octet 0–9 + migration V1.3→V1.4 testée avec une sauvegarde V1.3 réelle. Ne pas écraser
de données de progression : documenter l'offset avant/après dans le rapport de test.
