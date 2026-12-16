# Fiche de reprise : étape 9, les tutos (16/12/2026)

## Où on en est
Chaque conseil de l'app propose une vidéo à regarder, et un onglet « Tutos » les montre toutes : 4 thèmes, 2 niveaux, 8 vidéos.

## Comment ça marche
1. `conseils.py` trouve les 3 stats à travailler et le rang à viser sur chacune.
2. `tutos.py` choisit la vidéo : « Les bases » si le rang visé est Or, Platine ou Diamant, sinon « Pour aller plus loin ».

C'est le rang visé **sur cette stat** qui compte, pas le rang du joueur : un Champion lent dans les airs a droit aux bases des aerials.

## Ajouter ou remplacer une vidéo
Une ligne dans `tutos.py`. L'identifiant est dans l'adresse YouTube, après `v=`. Ensuite :
```
python tutos.py     # vérifie que chaque vidéo existe encore et vient de la bonne chaîne
```

## Les notions à retenir
- **Séparer les données du code** : les vidéos sont dans un dictionnaire, on peut en changer sans toucher à l'app.
- **`assert TUTOS.keys() == STATS.keys()`** : si on ajoute une stat en oubliant son tuto, le programme le dit tout de suite.

## Pour tester si tu as retenu
1. Un joueur Grand Champion doit viser « Platine » sur le boost : quel niveau de tuto il reçoit ?
2. Pourquoi une miniature avec un lien plutôt qu'un lecteur YouTube dans la page ?
