# ReplayIQ - Étape 2 : transformer les replays JSON en tableau de stats avec pandas
# Lancer : python stats.py   (après main.py, qui remplit data/raw/)

import json
from pathlib import Path

import pandas as pd

# 1. Une ligne par joueur et par replay
lignes = []
for fichier in Path("data/raw").glob("*/*.json"):  # data/raw/<groupe>/<replay>.json
    replay = json.loads(fichier.read_text(encoding="utf-8"))
    pros = replay.get("joueurs_pros", [])
    buts = {c: replay[c]["stats"]["core"]["goals"] for c in ("blue", "orange")}
    for couleur, adverse in (("blue", "orange"), ("orange", "blue")):
        for joueur in replay[couleur]["players"]:
            if "name" not in joueur or "stats" not in joueur:  # joueur sans pseudo ou sans stats (rare) : on saute
                continue
            lignes.append({
                "replay": replay["id"],
                "groupe": fichier.parent.name,  # nom du sous-dossier : moi, pros, 1-or...
                "pro": joueur["name"] in pros,
                "date": replay["date"],
                "joueur": joueur["name"],
                "equipe": couleur,
                "victoire": buts[couleur] > buts[adverse],
                "stats": joueur["stats"],  # dictionnaire imbriqué : on l'aplatit juste après
            })

# json_normalize transforme {"core": {"goals": 3}} en une colonne "core.goals"
df = pd.json_normalize(lignes)
df.columns = [c.removeprefix("stats.") for c in df.columns]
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
