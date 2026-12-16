# ReplayIQ
Coach IA pour Rocket League : analyse les replays d'un joueur et génère des conseils pour monter en MMR.

## Vision
- L'IA s'appuie sur des replays de joueurs pros (RLCS, publics sur ballchasing.com) ; le joueur choisit
  le pro dont le style lui plaît, et les conseils (game sense, prise de décision) suivent ce style.
- À terme : produit complet et monétisé (freemium), avec une bibliothèque de tutos de mécaniques
  reliée à l'analyse ("tu rates tes aerials → tuto aerial").
- Ne pas mettre "Rocket League" dans le nom du produit (marque Epic/Psyonix).

## Feuille de route
0. Installation (Python, PyCharm, Git, Claude Code, compte ballchasing + clé API, replays)  ✅
1. Récupérer les replays via l'API ballchasing.com  ✅ (main.py → data/raw/)
2. Calculer les stats avec pandas  ✅ (stats.py → data/stats.csv)
3. Graphiques de progression  ✅ (graphiques.py → docs/img/)
4. Comparaison au rang / aux pros  ✅ (comparaison.py ; main.py télécharge les groupes de référence)
5. Conseils automatiques  ✅ (conseils.py, règles par stat)
6. App web  ✅ (app.py, Streamlit) en ligne sur replayiq.streamlit.app
7. 3 modes, pros sous contrat (pros.py), stats détaillées (profil.py), identité visuelle (style.css, icones.py)  ✅
8. Modèle d'estimation du rang  ✅ (modele.py, scikit-learn ; bon rang : 54 % en 1v1, 52 % en 2v2, 47 % en 3v3)
9. Bibliothèque de tutos reliée aux conseils  ✅ (tutos.py ; `python tutos.py` vérifie les liens)

## Règles de travail
- Toujours utiliser le skill `ponytail` : le charger au début de chaque session, avant de toucher au code.
- Petites étapes, code commenté en français.
- À chaque jalon : une fiche de reprise (docs/reprise/) et un brouillon de post LinkedIn.
- La clé API ballchasing va dans un fichier .env, jamais dans le code ni sur GitHub.