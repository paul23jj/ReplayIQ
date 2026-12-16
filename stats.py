# ReplayIQ - Étape 2 : transformer les replays JSON en tableau de stats avec pandas
# Lancer : python stats.py   (après main.py, qui remplit data/raw/)

import json
from pathlib import Path

import pandas as pd

from comparaison import JOUEUR, MON_COMPTE
from pros import PROS

MODES = {"ranked-standard": "3v3", "ranked-doubles": "2v2", "ranked-duels": "1v1"}
RANGS_FR = {"Gold": "Or", "Platinum": "Platine", "Diamond": "Diamant", "Silver": "Argent"}  # les autres restent en anglais


def rang_fr(joueur):
    """{"name": "Gold II Division 3"} -> "Or II". None si ballchasing ne connaît pas le rang du joueur."""
    nom = (joueur.get("rank") or {}).get("name", "").split(" Division")[0]
    for anglais, francais in RANGS_FR.items():
        nom = nom.replace(anglais, francais)
    return nom or None


def numero_compte(joueur):
    """L'identifiant unique d'un joueur : "steam:7656..."."""
    compte = f"{joueur['id'].get('platform')}:{joueur['id'].get('id')}"
    if joueur["id"].get("player_number"):  # écran partagé : l'invité joue sur le même compte, on le sépare
        compte += f"#{joueur['id']['player_number']}"
    return compte


def lignes_replay(replay, groupe):
    """Une ligne par joueur du replay."""
    mode = MODES.get(replay.get("playlist_id"))
    if not mode:  # partie non classée (casual, tournoi, privée...) : on ne la mélange pas avec le reste
        return []
    lignes = []
    pros = replay.get("joueurs_pros", [])
    buts = {c: replay[c]["stats"]["core"]["goals"] for c in ("blue", "orange")}
    for couleur, adverse in (("blue", "orange"), ("orange", "blue")):
        for joueur in replay[couleur]["players"]:
            if "name" not in joueur or "stats" not in joueur:  # joueur sans pseudo ou sans stats (rare) : on saute
                continue
            compte = numero_compte(joueur)
            pseudo, structure = PROS.get(compte, (joueur["name"], ""))  # pseudo officiel, même s'il joue sous un autre nom
            if compte == MON_COMPTE:
                if replay["date"] < "2025":  # mes vieilles parties ne reflètent plus mon niveau
                    continue
                pseudo = JOUEUR
            if groupe == "pros" and not structure:  # dans ces parties, seul le pro nous intéresse
                continue
            lignes.append({
                "replay": replay["match_guid"],  # la partie, pas le fichier : deux joueurs peuvent uploader la même
                "groupe": groupe,  # moi, pros, 1-or...
                "pro": bool(structure) or joueur["name"] in pros,  # sous contrat, ou marqué pro par ballchasing
                "mode": mode,
                "date": replay["date"],
                "map": replay.get("map_name"),
                "joueur": pseudo,
                "compte": compte,  # identifiant unique : deux joueurs peuvent avoir le même pseudo
                "rang": rang_fr(joueur),
                "buts_equipe": buts[couleur],
                "buts_adverses": buts[adverse],
                "equipe": couleur,
                "victoire": buts[couleur] > buts[adverse],
                "stats": joueur["stats"],  # dictionnaire imbriqué : aplati par tableau()
            })
    return lignes


def tableau(lignes):
    """json_normalize transforme {"core": {"goals": 3}} en une colonne "core.goals"."""
    df = pd.json_normalize(lignes)
    if df.empty:
        return df
    df.columns = [c.removeprefix("stats.") for c in df.columns]
    # Partie uploadée deux fois : on garde la copie avec le plus de buts (l'autre joueur a pu quitter avant la fin)
    ordre = (df["buts_equipe"] + df["buts_adverses"]).sort_values(ascending=False, kind="stable").index
    return df.loc[ordre].drop_duplicates(["groupe", "replay", "compte"]).sort_index()


# Ce bloc ne s'exécute que si on lance CE fichier (pas quand recherche.py l'importe)
if __name__ == "__main__":
    # 1. Tous les replays téléchargés
    lignes = []
    for fichier in Path("data/raw").glob("*/*.json"):  # data/raw/<groupe>/<replay>.json
        lignes += lignes_replay(json.loads(fichier.read_text(encoding="utf-8")), fichier.parent.name)
    df = tableau(lignes)
    assert len(df) > 0, "Aucun replay dans data/raw : lance d'abord main.py"
    print(f"{df['replay'].nunique()} replays, {len(df)} lignes joueur, {len(df.columns)} colonnes\n")

    # 2. Les stats qui comptent pour progresser (choix de départ, à affiner plus tard)
    CLES = {
        "core.score": "score",
        "core.shooting_percentage": "% tirs transformés en but",
        "boost.bpm": "boost utilisé/min",
        "boost.percent_zero_boost": "% temps à 0 boost",
        "movement.avg_speed": "vitesse moyenne",
        "movement.percent_supersonic_speed": "% temps supersonique",
        "positioning.percent_behind_ball": "% temps derrière la balle",
        "positioning.avg_distance_to_mates": "distance aux mates",
    }

    # 3. Moyenne par joueur (seulement ceux vus dans au moins 3 replays, sinon c'est du bruit)
    parties = df["joueur"].value_counts()
    habitues = df[df["joueur"].isin(parties[parties >= 3].index)]
    print("=== Moyennes par joueur (3 replays ou plus) ===")
    print(habitues.groupby("joueur")[list(CLES)].mean().rename(columns=CLES).round(1).T, "\n")

    # 4. Qu'est-ce qui change entre une victoire et une défaite ?
    print("=== Victoire vs défaite (tous joueurs) ===")
    print(df.groupby("victoire")[list(CLES)].mean().rename(columns=CLES, index={True: "victoire", False: "défaite"}).round(1).T)

    # 5. On sauvegarde le tableau complet pour les graphiques de l'étape 3
    df.to_csv("data/stats.csv", index=False)
    print("\nTableau complet enregistré dans data/stats.csv")
