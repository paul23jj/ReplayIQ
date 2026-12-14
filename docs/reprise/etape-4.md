# Fiche de reprise : étape 4, comparaison aux rangs et aux pros (14/12/2026)

## Où on en est
- ✅ Étape 4 : `comparaison.py` te situe, stat par stat, entre les rangs Or et Grand Champion, et par rapport à un pro
- ⏭️ Prochaine étape : **étape 5**, transformer ces écarts en conseils écrits (« tu manques de vitesse → … »)

## Ce qui a changé
- **`main.py`** télécharge maintenant 7 **groupes** de replays, chacun dans son dossier `data/raw/<groupe>/` :
  `moi`, `pros`, `1-or`, `2-platine`, `3-diamant`, `4-champion`, `5-grand-champion` (10 replays chacun, en 3v3 classé).
  Le filtre ballchasing `min-rank` / `max-rank` permet de ne garder que des parties d'un rang donné.
- **`stats.py`** ajoute 2 colonnes : `groupe` (le nom du dossier) et `pro` (vrai si ce joueur est un pro).
- **`comparaison.py`** (nouveau) :
  1. Calcule le **profil moyen de chaque rang** (`groupby("groupe").mean()`)
  2. Calcule le profil du **pro choisi** (`PRO = None` → le pro le plus présent)
  3. Pour chaque stat, cherche **le rang dont tu es le plus proche** (`(profil - toi).abs().idxmin()`)
  4. Calcule ton **écart en %** avec le pro, puis ton **niveau estimé** (le rang qui revient le plus)
  5. Dessine `docs/img/comparaison.png`

## Le choix des stats (important à savoir expliquer)
Je n'ai gardé que les stats qui **montent nettement avec le rang** dans les données :
| Stat | Or | Grand Champion |
|---|---|---|
| Vitesse moyenne | 1359 | 1575 |
| % temps supersonique | 7 % | 18 % |
| Boost utilisé / min | 255 | 405 |
| % temps haut en l'air | 1,5 % | 6 % |

À l'inverse, le « % temps derrière la balle » est à peu près le même à tous les rangs (~72 %).
Il ne sert donc à rien pour deviner un niveau.

## Validation
Le joueur de démo (KitchenView) vient du groupe **Or**, et le script l'estime bien **Or**. ✅
Ce n'est qu'un seul test : avec 10 replays par rang, les moyennes restent fragiles.

## Les notions pandas nouvelles
| Code | Ce que ça fait |
|---|---|
| `df["groupe"].str[0].str.isdigit()` | Garder les groupes qui commencent par un chiffre (les rangs) |
| `serie.abs().idxmin()` | L'étiquette (ici le rang) de la plus petite valeur |
| `serie.mode()[0]` | La valeur la plus fréquente |
| `fichier.parent.name` | Le nom du dossier qui contient le fichier |

## Pour relancer
```
python main.py
python stats.py
python comparaison.py
```

## À faire de ton côté (toujours !)
Uploader **tes** replays sur ballchasing. `comparaison.py` cherche déjà `JOUEUR = "Raélité"` et passera
automatiquement sur toi dès que tes parties seront dans `data/raw/moi/`.
Tu peux aussi changer `PRO = "…"` pour te comparer à un autre pro.

## Pour tester si tu as retenu
1. Pourquoi on a retiré « % temps derrière la balle » de la comparaison ?
2. À quoi sert le filtre `min-rank` / `max-rank` dans `main.py` ?
3. Comment le script décide-t-il de ton « niveau estimé » ?
