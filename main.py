# ReplayIQ - Étapes 1 et 4 : télécharger les replays depuis ballchasing.com
# Mes replays + des replays de référence (par rang, et de pros) pour comparer.
# Lancer : python main.py        (ou le bouton ▶ de PyCharm)
#          python main.py moi    -> seulement mes parties (quelques secondes)
# Doc de l'API : https://ballchasing.com/doc/api

import json
import os
import re
import sys
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

from comparaison import MON_COMPTE
from pros import PROS

API = "https://ballchasing.com/api"
DOSSIER = Path("data/raw")  # un sous-dossier par groupe (ignoré par Git)
NB_REPLAYS = 100            # combien de replays récents par rang et par mode (200 max : une page de l'API)
NB_PAR_PRO = 10             # et par pro sous contrat et par mode (liste dans pros.py)

# Les modes classés : nom affiché -> nom de la playlist chez ballchasing
MODES = {"3v3": "ranked-standard", "2v2": "ranked-doubles", "1v1": "ranked-duels"}

# Chaque rang = un dossier + les filtres de recherche ballchasing
RANGS = {
    "1-or": {"min-rank": "gold-1", "max-rank": "gold-3"},
    "2-platine": {"min-rank": "platinum-1", "max-rank": "platinum-3"},
    "3-diamant": {"min-rank": "diamond-1", "max-rank": "diamond-3"},
    "4-champion": {"min-rank": "champion-1", "max-rank": "champion-3"},
    "5-grand-champion": {"min-rank": "grand-champion-1", "max-rank": "grand-champion-3"},
}

# 1. Lire la clé API dans le fichier .env (jamais écrite dans le code)
load_dotenv()
cle = os.getenv("BALLCHASING_API_KEY", "")
if not cle or cle == "ta_cle_ici":
    sys.exit("Mets ta clé API ballchasing dans le fichier .env (voir .env.example).")

# Une "session" garde la clé dans l'en-tête de toutes les requêtes
session = requests.Session()
session.headers["Authorization"] = cle


def appel(url, **params):
    """GET sur l'API. Si on va trop vite (code 429), on attend et on réessaie au lieu de planter."""
    attente_min = 5  # l'API répond parfois "attends 0 s" : on attend quand même, de plus en plus longtemps
    while True:
        r = session.get(url, params=params)
        if r.status_code != 429:
            r.raise_for_status()  # stoppe le script si une autre erreur arrive
            return r.json()
        attente = max(int(r.headers.get("Retry-After", 60)), attente_min)
        attente_min = min(attente_min * 2, 120)
        print(f"  … limite de l'API atteinte, pause de {attente} s")
        time.sleep(attente)


# 2. Ping : vérifie que la clé marche et dit à qui elle appartient
reponse = session.get(API + "/")
if reponse.status_code == 401:
    sys.exit("Clé API refusée : vérifie-la sur https://ballchasing.com/upload")
reponse.raise_for_status()  # stoppe le script si une autre erreur arrive
moi = reponse.json()
print(f"Connecté en tant que {moi['name']} ({moi['type']})")

# 3. Pour chaque groupe : chercher les replays, puis télécharger le détail de chacun
# La liste de toutes les recherches à faire : (dossier, nom affiché, filtres, nombre de replays)
recherches = [("moi", "moi", {"player-id": MON_COMPTE}, 200)]  # mes parties, même uploadées par un autre joueur
for mode, playlist in MODES.items():
    for rang, filtres in RANGS.items():
        recherches.append((rang, f"{rang} {mode}", {**filtres, "playlist": playlist}, NB_REPLAYS))
    for compte, (pseudo, equipe) in PROS.items():  # un pro = une recherche sur son compte
        recherches.append(("pros", f"{pseudo}, {equipe} {mode}", {"player-id": compte, "playlist": playlist}, NB_PAR_PRO))

if "moi" in sys.argv:
    recherches = recherches[:1]

for groupe, nom, filtres, nombre in recherches:
    replays = appel(API + "/replays", **filtres, count=nombre, **{"sort-by": "replay-date"})["list"]
    print(f"\n[{nom}] {len(replays)} replays")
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
        replay = appel(f"{API}/replays/{r['id']}")
        # Le détail ne dit pas qui est pro, la liste oui : on recopie l'info
        replay["joueurs_pros"] = [p["name"] for c in ("blue", "orange") for p in r[c].get("players", []) if p.get("pro")]
        fichier.write_text(json.dumps(replay, indent=2), encoding="utf-8")
        # Sécurité : le titre est choisi par l'uploader ; on retire les caractères invisibles
        # (codes de contrôle) qui pourraient brouiller le terminal
        titre = "".join(c for c in r.get("replay_title", r["id"]) if c.isprintable())
        print(f"  ✓ {titre}")
        time.sleep(0.6)  # ~2 appels/s max pour un compte gratuit ; appel() gère le reste (code 429)

print(f"\nTerminé : les replays sont dans {DOSSIER}/<groupe>/")
