# Fiche de reprise : étape 8, le modèle de machine learning (16/12/2026)

## Où on en est
Le « niveau estimé » de l'app vient maintenant d'un modèle (`modele.py`) qui regarde une soixantaine de stats, au lieu de 4.

| Mode | Bon rang, avant | Bon rang, modèle | À un rang près, avant | À un rang près, modèle |
|---|---|---|---|---|
| 1v1 | 28 % | **54 %** | 70 % | **98 %** |
| 2v2 | 25 % | **52 %** | 69 % | **90 %** |
| 3v3 | 44 % | **47 %** | 82 % | **97 %** |

Au hasard, on aurait 20 % (5 rangs). Pour refaire la mesure : `python modele.py`.

## Les notions à retenir
- **Entraîner** : on montre au modèle des parties dont on connaît le rang. Il donne un poids à chaque stat.
- **Régression logistique** : elle additionne « stat × poids » et en tire une probabilité pour chaque rang.
  Malgré son nom, elle sert à classer. Des modèles plus compliqués (forêts aléatoires) ne faisaient pas mieux.
- **Tester sur du jamais vu** : noter un modèle sur ce qu'il a appris, c'est donner l'examen avec le corrigé.
- **Fuite de données** : le piège de cette étape. On trouvait 62 % en 3v3, mais des joueurs d'un même match étaient
  des deux côtés (entraînement et test). En gardant chaque match d'un seul côté, on tombe à 47 %. C'est le vrai chiffre.
- **Validation croisée** : on coupe les données en 5, chaque part sert de test une fois, puis on fait la moyenne.

## Les limites
- Le modèle s'arrête à Grand Champion : il ne connaît pas Supersonic Legend, faute de données.
- En 1v1, il classe 27 pros sur 71 en Champion : on manque de parties de haut niveau.
- Il hésite surtout entre deux rangs voisins.

## Pour tester si tu as retenu
1. Pourquoi 62 % était un faux bon résultat ?
2. Pourquoi comparer à 20 % ?
3. Pourquoi on a retiré les durées totales (« temps supersonique en secondes ») mais gardé les pourcentages ?
