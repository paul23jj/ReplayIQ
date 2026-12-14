# ReplayIQ - Étape 1 : télécharger mes replays depuis ballchasing.com
# Lancer : python main.py        (ou le bouton ▶ de PyCharm)
# Doc de l'API : https://ballchasing.com/doc/api

import json
import os
import sys
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

API = "https://ballchasing.com/api"
DOSSIER = Path("data/raw")  # les replays téléchargés atterrissent ici (ignoré par Git)
NB_REPLAYS = 10             # combien de replays récents on récupère

# 1. Lire la clé API dans le fichier .env (jamais écrite dans le code)
load_dotenv()
cle = os.getenv("BALLCHASING_API_KEY", "")
if not cle or cle == "ta_cle_ici":
    sys.exit("Mets ta clé API ballchasing dans le fichier .env (voir .env.example).")

# Une "session" garde la clé dans l'en-tête de toutes les requêtes
session = requests.Session()
session.headers["Authorization"] = cle

# 2. Ping : vérifie que la clé marche et dit à qui elle appartient
reponse = session.get(API + "/")
if reponse.status_code == 401:
    sys.exit("Clé API refusée : vérifie-la sur https://ballchasing.com/upload")
reponse.raise_for_status()  # stoppe le script si une autre erreur arrive
moi = reponse.json()
print(f"Connecté en tant que {moi['name']} ({moi['type']})")

# 3. Liste de mes derniers replays (ceux que j'ai uploadés sur ballchasing)
def chercher(filtres):
    """Renvoie la liste des replays qui correspondent aux filtres."""
    rep = session.get(API + "/replays", params={**filtres, "count": NB_REPLAYS, "sort-by": "replay-date"})
    rep.raise_for_status()
    return rep.json()["list"]

replays = chercher({"uploader": "me"})
if not replays:
    # Pas encore de replay à moi : on prend des matchs de pros en 3v3 classé pour avancer quand même
    print("Aucun replay à toi sur ballchasing -> je prends des replays de pros")
    replays = chercher({"pro": "true", "playlist": "ranked-standard"})
print(f"{len(replays)} replays trouvés")

# 4. Télécharger les stats détaillées de chaque replay en JSON
DOSSIER.mkdir(parents=True, exist_ok=True)
for r in replays:
    fichier = DOSSIER / f"{r['id']}.json"
    if fichier.exists():  # déjà téléchargé : on ne refait pas l'appel
        continue
    detail = session.get(f"{API}/replays/{r['id']}")
    detail.raise_for_status()
    fichier.write_text(json.dumps(detail.json(), indent=2), encoding="utf-8")
    print(f"  ✓ {r.get('replay_title', r['id'])}")
    # shortcut: pause fixe pour respecter la limite gratuite (~2 appels/s), à remplacer par une gestion du code 429 si on télécharge en masse
    time.sleep(0.6)

print(f"Terminé : les replays sont dans {DOSSIER}/")
