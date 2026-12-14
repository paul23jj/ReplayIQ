# Brouillon de post LinkedIn #3 : graphiques de progression

> À relire et adapter. Joins les 2 images de `docs/img/` (progression.png en premier).

---

📈 ReplayIQ, étape 3 : les stats deviennent des graphiques.

Un tableau de 102 colonnes, personne ne le lit. Alors j'ai appris matplotlib pour rendre les replays lisibles en un coup d'œil :

1️⃣ La progression d'un joueur match après match : score, temps sans boost, vitesse, placement.
Rond plein = victoire, rond vide = défaite.
2️⃣ La moyenne en victoire contre la moyenne en défaite.

Ce que j'ai retenu sur la dataviz :
🔹 jamais deux échelles différentes sur un même axe → un petit graphique par stat
🔹 des couleurs testées pour les daltoniens, et une info qui reste lisible même sans la couleur
🔹 écrire les valeurs plutôt que de les faire deviner

Et sur les données : quand le joueur passe moins de temps derrière la balle, les défaites arrivent. C'est le genre de lien que ReplayIQ transformera en conseil.

Prochaine étape : comparer un joueur à son rang et aux pros 🏆

🔗 github.com/paul23jj/ReplayIQ

#Python #Matplotlib #DataVisualization #IA #Esport #ProjetEtudiant
