# Fiche de reprise : étape 7, vrais pros, 3 modes et identité visuelle (16/12/2026)

## Où on en est
- L'app a 3 modes (1v1, 2v2, 3v3), une trentaine de stats, les vrais rangs et notre propre design.
- Données : 4 518 parties classées. Pros : les 72 joueurs des 24 équipes du Kick-Off RLCS 2027.

## Qui fait quoi
| Fichier | Rôle |
|---|---|
| `pros.py` | La liste des pros sous contrat et leur compte. **À mettre à jour après les transferts (fin le 11/01/2027)** |
| `main.py` | Télécharge les parties, par mode, par rang et par pro |
| `stats.py` | Transforme les replays en tableau (`data/stats.csv`) |
| `profil.py` | Calcule toutes les stats d'un joueur, d'un rang ou d'un pro |
| `recherche.py` | Cherche un joueur en direct sur ballchasing (ses 10 dernières parties) |
| `icones.py` | Le logo et les badges de rang (dessins à nous) |
| `style.css` | Les couleurs et la mise en page |
| `app.py` | Assemble le tout |

## Mettre les données à jour
```
python main.py moi  # rapide : seulement tes parties (puis stats.py)
python main.py      # long : ballchasing limite le nombre d'appels, le script attend tout seul
python stats.py
streamlit run app.py
```

## La recherche en direct
- Elle a besoin de la clé API en ligne : Streamlit Cloud > Manage app > Settings > **Secrets**, avec la ligne
  `BALLCHASING_API_KEY = "ta clé"`. Jamais dans le code ni sur GitHub.
- Elle ne trouve que les joueurs présents dans au moins un replay **public** sur ballchasing.
- Tous les visiteurs partagent le même quota (environ 90 recherches par heure). Les résultats sont gardés 1 h.

## Le bouton « Ajoute tes replays »
- L'app envoie les fichiers à ballchasing (`envoyer()` dans `recherche.py`), puis lit les stats qu'il renvoie.
- Les replays deviennent publics, sur ton compte ballchasing. Limites : 10 fichiers à la fois, 60 par heure pour tout le site.

## Les notions à retenir
- **Même partie, deux fichiers** : si deux joueurs uploadent le même match, il a deux `id` mais un seul `match_guid`.
  C'est lui qu'on utilise, sinon 231 parties comptaient double.
- **Identifier par compte, pas par pseudo** : plein de gens s'appellent « zen ». Le compte, lui, est unique.
- **Goal participation = (buts + passes) / buts de l'équipe.** On divise les totaux, on ne fait pas la moyenne
  des % de chaque match : sinon une victoire 1-0 pèserait autant qu'une victoire 8-0.
- **`escape(texte)`** : à utiliser sur tout texte venu d'Internet avant de le mettre dans du HTML.
- **Code 429** : l'API dit « trop de demandes ». On attend, de plus en plus longtemps, puis on réessaie.

## Ce qui reste faible
Le « niveau estimé » tombe sur le bon rang dans 44 % des cas en 3v3, 33 % en 1v1 et 24 % en 2v2.
C'est réglé à l'étape 8, avec un vrai modèle de machine learning : voir `etape-8.md`.

## Pour tester si tu as retenu
1. Pourquoi on ne compare jamais un joueur de 1v1 aux moyennes du 3v3 ?
2. Un joueur a 2 buts et 1 passe, son équipe a marqué 4 buts : quelle est sa goal participation ?
3. Quel fichier modifier quand un pro change d'équipe ?
