# Fiche de reprise : étape 3, graphiques avec matplotlib (14/12/2026)

## Où on en est
- ✅ Étape 3 : `graphiques.py` lit `data/stats.csv` et crée 2 images dans `docs/img/` (affichées sur le README GitHub)
- ⏭️ Prochaine étape : **étape 4**, comparer un joueur à son rang et aux pros

## Ce que fait `graphiques.py`
1. **Choisit le joueur** : la variable `JOUEUR` en haut du fichier. Si elle vaut `None`, il prend le joueur le plus présent.
   👉 Quand tu auras tes replays, mets ton pseudo : `JOUEUR = "Raélité"`
2. **`progression.png`** : 4 petits graphiques (score, 0 boost, supersonique, derrière la balle), match après match.
   Rond plein = victoire, rond vide = défaite. Les pointillés montrent la moyenne.
3. **`victoire_defaite.png`** : pour chaque stat, la moyenne en victoire (bleu) et en défaite (orange)

## Les notions matplotlib à retenir
| Code | Ce que ça fait |
|---|---|
| `fig, axes = plt.subplots(2, 2)` | Une figure découpée en 2×2 petits graphiques |
| `ax.plot(x, y)` | Une courbe |
| `ax.scatter(x, y)` | Des points |
| `ax.bar(noms, valeurs)` + `ax.bar_label(...)` | Des barres, avec la valeur écrite dessus |
| `ax.axhline(y, linestyle="--")` | Une ligne horizontale (ici la moyenne) |
| `fig.savefig("x.png", dpi=150)` | Enregistrer l'image |
| `pd.read_csv(..., parse_dates=["date"])` | Relire le CSV en reconnaissant les dates |

## Règles de dataviz appliquées (utile en entretien !)
- **Un graphique par stat** : le score (~500) et un pourcentage (~15) n'ont pas la même échelle.
  Les mettre sur le même axe écraserait l'une des deux courbes.
- **Couleurs testées pour les daltoniens**, et victoire/défaite visible aussi sans couleur (rond plein ou vide).
- **Valeurs écrites sur les barres** : on n'a pas à deviner en lisant l'axe.

## Ce que montrent les graphiques (10 replays de pros, à prendre avec des pincettes)
- Pour « bee », le temps passé derrière la balle baisse sur les derniers matchs (79 % → 65 %), et les 2 dernières parties finissent sur une défaite et un score bas.
- En moyenne, victoire = plus de temps derrière la balle (73 % contre 67 %).

## Pour relancer
```
python stats.py
python graphiques.py
```

## Pour tester si tu as retenu
1. Pourquoi ne pas mettre le score et le « % temps à 0 boost » sur le même graphique ?
2. Quelle ligne change pour que les graphiques portent sur toi ?
3. À quoi sert `sharex=True` dans `plt.subplots` ? (Indice : regarde l'axe « Match n° ».)
