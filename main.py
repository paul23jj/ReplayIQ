# ReplayIQ - Étapes 1 et 4 : télécharger les replays depuis ballchasing.com
# Mes replays + des replays de référence (par rang, et de pros) pour comparer.
# Lancer : python main.py        (ou le bouton ▶ de PyCharm)
# Doc de l'API : https://ballchasing.com/doc/api

import json
import os
import re
import sys
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

API = "https://ballchasing.com/api"
DOSSIER = Path("data/raw")  # un sous-dossier par groupe (ignoré par Git)
NB_REPLAYS = 10             # combien de replays récents par groupe

# Chaque groupe = un dossier + les filtres de recherche ballchasing
CLASSE = {"playlist": "ranked-standard"}  # 3v3 classé partout, pour comparer ce qui est comparable
GROUPES = {
    "moi": {"uploader": "me"},
    "pros": {**CLASSE, "pro": "true"},  # parties classées où joue au moins un pro
    "1-or": {**CLASSE, "min-rank": "gold-1", "max-rank": "gold-3"},
    "2-platine": {**CLASSE, "min-rank": "platinum-1", "max-rank": "platinum-3"},
    "3-diamant": {**CLASSE, "min-rank": "diamond-1", "max-rank": "diamond-3"},
    "4-champion": {**CLASSE, "min-rank": "champion-1", "max-rank": "champion-3"},
    "5-grand-champion": {**CLASSE, "min-rank": "grand-champion-1", "max-rank": "grand-champion-3"},
}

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

# 3. Pour chaque groupe : chercher les replays, puis télécharger le détail de chacun
for groupe, filtres in GROUPES.items():
    liste = session.get(API + "/replays", params={**filtres, "count": NB_REPLAYS, "sort-by": "replay-date"})
    liste.raise_for_status()
    replays = liste.json()["list"]
    print(f"\n[{groupe}] {len(replays)} replays")
    if not replays and groupe == "moi":
        print("  Aucun replay à toi sur ballchasing : sauvegarde et upload tes parties (voir docs/reprise)")

    dossier = DOSSIER / groupe
    dossier.mkdir(parents=True, exist_ok=True)
    for r in replays:
        # Sécurité : l'id sert de nom de fichier. On n'accepte qu'un vrai UUID, sinon un id
        # comme "../../x" pourrait écrire un fichier en dehors de data/raw.
        if not re.fullmatch(r"[0-9a-f-]{36}", r["id"]):
            print(f"  ✗ id de replay bizarre, ignoré : {r['id']!r}")
            continue
        fichier = dossier / f"{r['id']}.json"
        if fichier.exists():  # déjà téléchargé : on ne refait pas l'appel
            continue
        detail = session.get(f"{API}/replays/{r['id']}")
        detail.raise_for_status()
        replay = detail.json()
        # Le détail ne dit pas qui est pro, la liste oui : on recopie l'info
        replay["joueurs_pros"] = [p["name"] for c in ("blue", "orange") for p in r[c].get("players", []) if p.get("pro")]
        fichier.write_text(json.dumps(replay, indent=2), encoding="utf-8")
        # Sécurité : le titre est choisi par l'uploader ; on retire les caractères invisibles
        # (codes de contrôle) qui pourraient brouiller le terminal
        titre = "".join(c for c in r.get("replay_title", r["id"]) if c.isprintable())
        print(f"  ✓ {titre}")
        # shortcut: pause fixe pour respecter la limite gratuite (~2 appels/s), à remplacer par une gestion du code 429 si on télécharge en masse
        time.sleep(0.6)

print(f"\nTerminé : les replays sont dans {DOSSIER}/<groupe>/")
