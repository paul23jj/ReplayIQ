# ReplayIQ - Chercher un joueur en direct sur ballchasing, et y envoyer des replays (utilisé par app.py)
# Limite : on ne trouve que les joueurs présents dans au moins un replay public, uploadé par eux ou par un autre.

import os
import time
from collections import Counter

import requests
from dotenv import load_dotenv

from stats import MODES, lignes_replay, numero_compte, tableau

API = "https://ballchasing.com/api/replays"
# shortcut: 10 parties par joueur et un seul quota ballchasing pour tous les visiteurs (~1 000 appels/h, soit ~90 recherches/h),
# à remplacer par une base de données si l'app a beaucoup de visiteurs
NB_PARTIES = 10
DEBUT_REPLAY = b"TAGame.Replay_Soccar_TA"  # présent au début de tout fichier .replay


class Indisponible(Exception):
    """Ballchasing ne répond pas, ou nous demande de ralentir. La vraie raison va dans les logs (Manage app), pas à l'écran."""
    def __init__(self, raison):
        super().__init__(raison)
        print("Ballchasing indisponible :", raison, flush=True)


def raison(reponse):
    """Le code HTTP, avec une explication pour le cas le plus courant."""
    return f"code {reponse.status_code}" + (" : clé API absente ou refusée, vérifie les Secrets" if reponse.status_code in (401, 403) else "")


class ReplayRefuse(Exception):
    """Le fichier n'est pas un replay lisible."""


def cle():
    load_dotenv()  # sur ton PC : le fichier .env ; en ligne : les "Secrets" de Streamlit Cloud
    return {"Authorization": os.getenv("BALLCHASING_API_KEY", "")}


def appel(url, **params):
    try:
        r = requests.get(url, params=params, headers=cle(), timeout=10)
        if not r.ok:  # ici on n'attend pas en cas de code 429 : un visiteur ne doit pas patienter 2 minutes
            raise Indisponible(raison(r))
        return r.json()
    except requests.RequestException as erreur:
        raise Indisponible(type(erreur).__name__) from erreur


def chercher(pseudo, mode):
    """Les comptes qui portent ce pseudo : {compte: (pseudo, [identifiants de ses parties récentes])}."""
    playlist = next(p for p, m in MODES.items() if m == mode)
    nom = pseudo.replace('"', "").strip()
    for demande in (f'"{nom}"', nom):  # entre guillemets = pseudo exact ; sinon, les pseudos qui le contiennent
        replays = appel(API, **{"player-name": demande, "playlist": playlist, "count": 200, "sort-by": "replay-date"})["list"]
        if trouves := comptes_trouves(replays, nom):
            break
    return trouves


def comptes_trouves(replays, nom):
    trouves = {}
    for r in replays:
        # Sécurité : la clé API est la mienne, donc elle voit aussi mes replays privés. On ne montre que les publics.
        if r.get("visibility") != "public":
            continue
        for joueur in r["blue"].get("players", []) + r["orange"].get("players", []):
            if nom.lower() in joueur.get("name", "").lower() and joueur.get("id"):
                trouves.setdefault(numero_compte(joueur), (joueur["name"], []))[1].append(r["id"])
    # D'abord le pseudo exact, puis ceux qui ont le plus de parties
    return dict(sorted(trouves.items(), key=lambda t: (t[1][0].lower() != nom.lower(), -len(t[1][1]))))


def parties(compte, identifiants):
    """Les dernières parties d'un compte, au même format que stats.csv."""
    lignes = []
    for i in identifiants[:NB_PARTIES]:
        lignes += [l for l in lignes_replay(appel(f"{API}/{i}"), "recherche") if l["compte"] == compte]
        time.sleep(0.5)  # 2 appels/s max pour un compte gratuit
    return tableau(lignes)


def envoyer(contenu):
    """Publie un fichier .replay sur ballchasing et renvoie les lignes de ses joueurs (vide si partie non classée)."""
    if DEBUT_REPLAY not in contenu[:200]:  # sécurité : on ne transmet pas n'importe quel fichier avec ma clé
        raise ReplayRefuse
    try:
        r = requests.post("https://ballchasing.com/api/v2/upload", params={"visibility": "public"}, headers=cle(),
                          files={"file": ("partie.replay", contenu)}, timeout=30)
        if r.status_code not in (201, 409):  # 409 = déjà envoyé : la réponse donne quand même son identifiant
            raise Indisponible(raison(r))
        identifiant = r.json()["id"]
    except requests.RequestException as erreur:
        raise Indisponible(type(erreur).__name__) from erreur
    for _ in range(10):  # ballchasing met quelques secondes à lire le fichier
        replay = appel(f"{API}/{identifiant}")
        if replay["status"] != "pending":
            break
        time.sleep(2)
    else:
        raise Indisponible("replay toujours en lecture après 20 s")
    try:
        return lignes_replay(replay, "ajout")
    except KeyError as erreur:  # lecture ratée, ou équipe vide : pas de stats exploitables
        raise ReplayRefuse from erreur


if __name__ == "__main__":
    def partie(i, nom, visible="public"):
        return {"id": i, "visibility": visible, "orange": {}, "blue": {"players": [{"name": nom, "id": {"platform": "steam", "id": nom}}]}}
    t = comptes_trouves([partie("a", "zenith"), partie("b", "zenith"), partie("c", "Zen"), partie("d", "zen", "private")], "zen")
    assert list(t) == ["steam:Zen", "steam:zenith"] and t["steam:zenith"][1] == ["a", "b"]
    try:
        envoyer(b"pas un replay")
        raise AssertionError("un faux fichier doit être refusé")
    except ReplayRefuse:
        pass
    print("recherche.py : tests OK")
