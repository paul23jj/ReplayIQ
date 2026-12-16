# Brouillon de post LinkedIn #7 : le modèle de machine learning

> À relire et adapter avec tes mots. Image possible : une capture de l'app avec ton niveau estimé.

---

Mon premier modèle de machine learning trouvait le bon rang dans 62 % des cas. J'étais content. C'était faux.

Le modèle devine le rang d'un joueur de RL à partir de ses stats de match (vitesse, boost, placement...). Je le testais sur des joueurs qu'il n'avait jamais vus. Sauf que leurs coéquipiers et adversaires, eux, étaient dans l'entraînement. Et dans un match classé, tout le monde a à peu près le même rang.

En séparant aussi les matchs, le vrai score en 3v3 est de 47 %, contre 44 % pour mon ancienne méthode. Moins spectaculaire, mais il se trompe beaucoup moins fort : 97 % des estimations tombent à un rang près, contre 82 % avant. En 1v1, il passe de 28 à 54 %.

Ce que je retiens : quand un résultat est trop beau, chercher d'abord par où le modèle a triché.

Et le plus simple des modèles testés, une régression logistique, a fait au moins aussi bien que les plus compliqués.

À tester ici, avec votre pseudo : https://replayiq.streamlit.app
Le code : https://github.com/paul23jj/ReplayIQ

Je cherche un stage dans la data / l'IA.

#MachineLearning #Python #ScikitLearn #DataScience #Stage
