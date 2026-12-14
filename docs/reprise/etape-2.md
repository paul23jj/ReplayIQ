# Fiche de reprise : étape 2, stats avec pandas (14/12/2026)

## Où on en est
- ✅ Étape 2 : `stats.py` transforme les replays JSON en **un tableau** (1 ligne = 1 joueur dans 1 replay, 102 colonnes)
- ⏭️ Prochaine étape : **étape 3**, des graphiques (matplotlib) à partir de `data/stats.csv`

## Ce que fait `stats.py`, en 5 temps
1. **Lit chaque JSON** de `data/raw/` et crée une ligne par joueur (replay, date, pseudo, équipe, victoire ou non)
2. **Aplatit** les stats imbriquées avec `pd.json_normalize` : `{"core": {"goals": 3}}` devient la colonne `core.goals`
3. **Moyenne par joueur** avec `groupby("joueur").mean()`, uniquement pour les joueurs vus 3 fois ou plus
4. **Compare victoires et défaites** avec `groupby("victoire").mean()`
5. **Sauvegarde** tout dans `data/stats.csv` (ignoré par Git, comme les replays)

## Les notions pandas à retenir
| Code | Ce que ça fait |
|---|---|
| `pd.json_normalize(liste)` | Liste de dictionnaires → tableau (DataFrame) |
| `df["joueur"]` | Une colonne |
| `df["joueur"].value_counts()` | Combien de fois apparaît chaque valeur |
| `df[df["joueur"].isin(...)]` | Filtrer les lignes (garder seulement certaines) |
| `df.groupby("x")[cols].mean()` | Moyenne des colonnes `cols` pour chaque valeur de `x` |
| `.rename(columns=...)`, `.round(1)`, `.T` | Renommer, arrondir, pivoter le tableau (lignes ↔ colonnes) |
| `df.to_csv("fichier.csv")` | Sauvegarder le tableau |

## Ce que disent les premiers chiffres (10 replays de pros)
- En victoire, les joueurs passent **73 %** du temps derrière la balle, contre **67,5 %** en défaite.
  Ça confirme le conseil classique : ne pas se faire dépasser par l'action.
- Le boost utilisé et la vitesse ne changent presque pas entre victoire et défaite.
- ⚠️ 10 replays, c'est trop peu pour conclure : ce sont des pistes, pas des vérités.

## Pour relancer
```
python main.py    # (si besoin de nouveaux replays)
python stats.py
```

## Pour tester si tu as retenu
1. Pourquoi faut-il « aplatir » les stats avant d'en faire un tableau ?
2. Écris la ligne qui donne la moyenne de `core.goals` par équipe (`equipe`).
3. Pourquoi on ignore les joueurs vus moins de 3 fois ?

## Toujours à faire de ton côté
- Sauvegarder et uploader **tes** replays sur ballchasing, pour que l'analyse porte sur toi.
