# ReplayIQ

Coach IA qui analyse des replays de jeu de voiture-football et compare ta façon de jouer à celle des pros, pour t'aider à monter en rang.

**Essayer l'app : [replayiq.streamlit.app](https://replayiq.streamlit.app)**

## Avancement
- [x] 0. Installation
- [x] 1. Récupérer les replays via l'API [ballchasing.com](https://ballchasing.com/doc/api)
- [x] 2. Calculer les stats avec pandas
- [x] 3. Graphiques de progression
- [x] 4. Comparaison au rang / aux pros
- [x] 5. Conseils automatiques
- [x] 6. App web (Streamlit)
- [x] 7. Modes 1v1 / 2v2 / 3v3, pros sous contrat, une trentaine de stats
- [x] 8. Estimation du rang par machine learning (scikit-learn), testée sur des joueurs et des matchs jamais vus
- [x] 9. Tutos vidéo reliés aux conseils, selon le niveau

## Lancer le projet
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
copy .env.example .env          # puis mets ta clé API ballchasing dedans
python main.py                  # télécharge tes replays + des replays de référence (rangs, pros) dans data/raw/
python stats.py                 # calcule les stats -> data/stats.csv
python graphiques.py            # crée les graphiques -> docs/img/
python comparaison.py           # te situe par rapport aux rangs et à un pro
python conseils.py              # tes 3 priorités, avec conseil et tuto
streamlit run app.py            # l'app web : tout ça dans ton navigateur
```

## Aperçu
![L'app : les stats d'un joueur, comparées aux rangs et à un pro](docs/img/app.png)
![Comparaison aux rangs et à un pro](docs/img/comparaison.png)
![Progression d'un joueur match après match](docs/img/progression.png)
![Moyennes en victoire vs en défaite](docs/img/victoire_defaite.png)
