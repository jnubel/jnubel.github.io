# Site personnel

## Mise en route (une fois)
1. Créer un dépôt GitHub et y déposer ces fichiers (dont le dossier caché `.github`), branche `main`.
2. Settings > Pages > Source : **GitHub Actions**.
3. Compléter `_config.yml` et `bio.md`.

## Ajouter un élément
1. Copier un modèle de `_templates/` et le remplir.
2. Déposer les images ou sons dans `assets/medias/`.
3. Déposer le fichier `.md` dans `inbox/` (interface web de GitHub, y compris sur téléphone).

La publication est automatique : validation, rangement, construction, mise en ligne.
Un fichier invalide reste dans `inbox/`, le reste du site est publié et l'exécution est marquée en échec
(le motif apparaît dans l'onglet Actions).

## Corriger ou supprimer
Modifier ou supprimer le fichier dans `_agenda/`, `_publications/`, `_disques/` ou `_medias/`.
Renvoyer dans `inbox/` un fichier avec la même date (ou année) et le même titre remplace l'ancien.

## À savoir
GitHub peut suspendre la tâche nocturne d'un dépôt public resté 60 jours sans activité :
la réactiver dans l'onglet Actions.
