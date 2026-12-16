# Brouillon de post LinkedIn #6 : l'app web

> À relire et adapter avec tes mots. Le mieux : une courte vidéo (20 s) où tu changes de joueur ou de pro
> dans l'app (enregistrement d'écran avec Win+G).

---

Mon projet ReplayIQ est en ligne : https://replayiq.streamlit.app

Tu choisis un mode (1v1, 2v2 ou 3v3), un joueur et un pro sous contrat. Chaque stat s'affiche comme une barre de lecture graduée avec les rangs : tu vois tout de suite où le joueur se situe, et les points à bosser en premier.

Derrière, il y a 4 711 parties classées, récupérées avec l'API de ballchasing.com, nettoyées avec pandas et affichées avec Streamlit. J'ai commencé ce projet avec les bases de Python.

Est-ce que l'estimation est fiable ? J'ai vérifié en 3v3 sur 359 joueurs : elle tombe sur le bon rang dans 44 % des cas, et à un rang près dans 82 % des cas. Pas mal avec seulement 4 stats, mais c'est moins bon en 1v1 et en 2v2. C'est ce que je veux améliorer ensuite.

Ce que j'ai appris en route : un code qui marche sur 60 parties peut planter sur 4 000 (des joueurs sans pseudo, par exemple), et il faut se méfier de toutes les données qui viennent d'Internet, même d'un simple pseudo.

Je cherche un stage dans la data / l'IA. Si le projet vous parle, écrivez-moi en message privé.

Le code : https://github.com/paul23jj/ReplayIQ

#Python #Streamlit #DataScience #Esport #Stage
