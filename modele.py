# ReplayIQ - Étape 8 : estimer le rang d'un joueur avec un modèle de machine learning
# Lancer : python modele.py   -> mesure la fiabilité du modèle dans chaque mode
# L'app l'entraîne au démarrage (quelques secondes) : pas de fichier de modèle à garder à jour.

import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def colonnes_utiles(lignes):
    """Les stats données au modèle : toutes, sauf les durées totales, qui dépendent surtout de la longueur du match."""
    return [c for c in lignes.select_dtypes("number")
            if c.startswith(("core.", "boost.", "movement.", "positioning.", "demo."))
            and ".time_" not in c and c != "movement.total_distance" and lignes[c].notna().mean() > 0.5]


def entrainer(rangs):
    """Apprend à reconnaître le rang à partir des parties de référence. Une ligne = un joueur dans une partie."""
    colonnes = colonnes_utiles(rangs)
    modele = make_pipeline(
        SimpleImputer(),                             # case vide -> moyenne de la colonne
        StandardScaler(),                            # met toutes les stats à la même échelle
        LogisticRegression(alpha=10, max_iter=3000))  # donne un poids à chaque stat, puis une probabilité par rang
    modele.fit(rangs[colonnes], rangs["groupe"])
    return modele, colonnes


def estimer(entraine, lignes):
    """Le rang le plus probable d'un joueur : la moyenne des probabilités de ses parties."""
    modele, colonnes = entraine
    chances = modele.predict_proba(lignes[colonnes]).mean(axis=0)
    return modele.classes_[chances.argmax()][2:].replace("-", " ").title()  # "5-grand-champion" -> "Grand Champion"


def blocs(lignes):
    """Un numéro par bloc de parties reliées par des joueurs communs.
    Les joueurs d'un même match ont le même rang : si l'un sert à l'entraînement et l'autre au test, le modèle triche."""
    numero = pd.Series(range(len(lignes)), index=lignes.index)
    while True:  # chaque ligne prend le plus petit numéro de son match, puis de son joueur, jusqu'à ce que rien ne bouge
        nouveau = numero.groupby(lignes["replay"]).transform("min").groupby(lignes["compte"]).transform("min")
        if nouveau.equals(numero):
            return numero
        numero = nouveau


def evaluer(rangs, essais=5):
    """Teste le modèle sur des joueurs et des matchs jamais vus. Renvoie (nb de joueurs, % exact, % à un rang près)."""
    from sklearn.model_selection import StratifiedGroupKFold
    ordre, groupes, scores = sorted(rangs["groupe"].unique()), blocs(rangs), []
    for essai in range(essais):  # plusieurs découpages au hasard : un seul pourrait être un coup de chance
        ecarts = []
        for train, test in StratifiedGroupKFold(5, shuffle=True, random_state=essai).split(rangs, rangs["groupe"], groupes):
            entraine = entrainer(rangs.iloc[train])
            for _, parties in rangs.iloc[test].groupby("compte"):
                if len(parties) >= 3:
                    vrai = parties["groupe"].mode()[0]
                    noms = [g[2:].replace("-", " ").title() for g in ordre]
                    ecarts.append(abs(noms.index(estimer(entraine, parties)) - ordre.index(vrai)))
        scores.append([np.mean(np.array(ecarts) == 0) * 100, np.mean(np.array(ecarts) <= 1) * 100])
    return len(ecarts), *np.mean(scores, axis=0)


if __name__ == "__main__":
    from comparaison import charger

    # a et b partagent le match 1, b et c le match 2 : un seul bloc. d est à part.
    essai = blocs(pd.DataFrame({"replay": [1, 1, 2, 2, 3], "compte": list("abbcd")}))
    assert essai[:4].nunique() == 1 and essai[4] != essai[0]
    for mode in ("1v1", "2v2", "3v3"):
        nb, exact, proche = evaluer(charger(mode)[1])
        print(f"{mode} : bon rang {exact:.0f} %, à un rang près {proche:.0f} %  ({nb} joueurs jamais vus ; au hasard : 20 %)")
