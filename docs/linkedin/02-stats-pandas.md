# Brouillon de post LinkedIn #2 : premières stats avec pandas

> À relire et adapter. Mets une capture du tableau « Victoire vs défaite » affiché dans le terminal.

---

📊 ReplayIQ, semaine 2 : les replays deviennent des données.

Chaque replay récupéré sur ballchasing.com est un gros fichier JSON, avec des stats rangées dans des stats.
Avec pandas, je les transforme en un seul tableau : une ligne par joueur et par match, 102 colonnes (boost, vitesse, placement, tirs…).

Première question posée aux données : **qu'est-ce qui change entre une victoire et une défaite ?**

Sur mes 10 premiers replays de joueurs pros :
➡️ en victoire, ils passent 73 % du temps derrière la balle, contre 67 % en défaite
➡️ le boost utilisé et la vitesse moyenne, eux, ne bougent presque pas

L'échantillon est encore trop petit pour conclure, mais c'est exactement le genre de signal que ReplayIQ devra transformer en conseil : « reste derrière l'action ».

Ce que j'ai appris : json_normalize, groupby, filtrer un DataFrame.
Prochaine étape : les graphiques 📈

🔗 github.com/paul23jj/ReplayIQ

#Python #Pandas #DataAnalysis #IA #Esport #ProjetEtudiant
