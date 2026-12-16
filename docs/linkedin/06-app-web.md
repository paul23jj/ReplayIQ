# Brouillon de post LinkedIn #6 : l'app web

> À relire et adapter avec tes mots. Le mieux : une courte vidéo (20 s) où tu changes de joueur ou de pro
> dans l'app (enregistrement d'écran avec Win+G).

---

Mon projet ReplayIQ est en ligne : https://replayiq.streamlit.app

Tu choisis un joueur et un pro, et l'app te montre à quel rang correspond son jeu et les 3 points à bosser en premier.

Derrière, il y a 1 200 parties classées 3v3, récupérées avec l'API de ballchasing.com, nettoyées avec pandas et affichées avec Streamlit. J'ai commencé ce projet avec les bases de Python.

Est-ce que l'estimation est fiable ? J'ai vérifié sur 364 joueurs : elle tombe sur le bon rang dans 44 % des cas, et à un rang près dans 82 % des cas. Pas mal avec seulement 4 stats, mais elle se trompe souvent sur les joueurs Platine. C'est ce que je veux améliorer ensuite.

Ce que j'ai appris en route : un code qui marche sur 60 parties peut planter sur 1 200 (des joueurs sans pseudo, par exemple), et il faut se méfier de toutes les données qui viennent d'Internet, même d'un simple pseudo.

Je cherche un stage dans la data / l'IA. Si le projet vous parle, écrivez-moi en message privé.

Le code : https://github.com/paul23jj/ReplayIQ

#Python #Streamlit #DataScience #Esport #Stage
