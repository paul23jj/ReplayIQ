# Fiche de reprise : étape 5, conseils automatiques (14/12/2026)

## Où on en est
- ✅ Étape 5 : `conseils.py` donne **tes 3 priorités**, chacune avec un objectif chiffré, un conseil de jeu et un tuto
- ⏭️ Prochaine étape : **étape 6**, l'app web (une page où l'on voit tout ça sans terminal)

## Comment ça marche
1. `from comparaison import ...` récupère les profils calculés à l'étape 4.
   ⚠️ Importer un fichier **exécute tout son code** : c'est pour ça que le tableau de comparaison s'affiche aussi.
2. Pour chaque stat, la **cible** est la moyenne du **rang juste au-dessus** de toi.
   Si tu dépasses déjà le Grand Champion, la cible devient le pro.
3. On calcule **combien il te manque, en %**, puis on trie du plus gros manque au plus petit.
4. On affiche les 3 premiers, avec le conseil et le tuto du dictionnaire `CONSEILS`.
5. Bonus : la stat où tu es **le plus loin du pro** choisi.

C'est un système **à base de règles** : pas d'IA générative, mais chaque conseil est explicable.
Le tuto associé à chaque stat prépare la future bibliothèque de tutos (« tu rates tes aerials → tuto aerial »).

## Exemple (joueur de démo, rang Or)
```
1. % temps haut en l'air : 1.5, objectif 2.5 (niveau Platine, il te manque 40 %)
   👉 Tu joues presque toujours au sol ...
   🎓 Tuto : Aerials : décollage rapide et contrôle en l'air
```

## Limites connues (à dire honnêtement en entretien)
- Le manque en % **gonfle les petites stats** : passer de 1,5 à 2,5 fait 40 %, alors que l'écart réel est faible.
  Piste : mesurer l'écart en « nombre de rangs ».
- 10 replays par rang : les moyennes bougent beaucoup d'un téléchargement à l'autre.
- 4 stats seulement : rien encore sur les rotations ou les décisions (game sense).

## Les notions Python nouvelles
| Code | Ce que ça fait |
|---|---|
| `from fichier import variable` | Réutiliser ce qu'un autre fichier a calculé (et l'exécuter au passage) |
| `liste.sort(reverse=True)` | Trier du plus grand au plus petit (ici, sur le premier élément de chaque tuple) |
| `enumerate(liste, start=1)` | Numéroter les éléments en partant de 1 |
| `max(dico, key=dico.get)` | La clé qui a la plus grande valeur |
| `a, b = (x, y) if condition else (z, w)` | Choisir 2 valeurs d'un coup selon une condition |

## Pour relancer
```
python conseils.py
```

## Pour tester si tu as retenu
1. Pourquoi le tableau de l'étape 4 s'affiche quand on lance `conseils.py` ?
2. Comment le script choisit-il l'objectif d'une stat ?
3. Quelle est la limite du « manque en % », et comment la corriger ?
