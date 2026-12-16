# ReplayIQ - Étape 4 : se comparer aux rangs et à un pro
# Lancer : python comparaison.py   (après main.py puis stats.py)
# Les fonctions sont aussi réutilisées par conseils.py et app.py.

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Sécurité : les pseudos viennent d'inconnus (ballchasing). Sans ça, un pseudo comme "$\x$"
# est lu comme une formule de maths et fait planter le graphique.
plt.rcParams["text.parse_math"] = False

JOUEUR = "Raolito_"   # ton pseudo ; s'il n'est pas dans les replays, on prend un joueur de démo
MON_COMPTE = "epic:096f4a286bd64d6aa890ad6e9c65bc17"  # ton compte : lui ne change pas, même si tu changes de pseudo
PRO = None           # le pro auquel tu veux ressembler ; None = le pro le plus présent
BLEU, ORANGE, GRIS, TEXTE = "#257de0", "#f47230", "#9c9c9c", "#191919"

# Les stats qui montent nettement avec le rang (vérifié sur les replays de référence)
STATS = {
    "movement.avg_speed": "Vitesse moyenne",
    "movement.percent_supersonic_speed": "% temps supersonique",
    "boost.bpm": "Boost utilisé / min",
    "movement.percent_high_air": "% temps haut en l'air",
}


def charger(mode="3v3"):
    """Lit le tableau de stats et sépare : tous les non-pros, ceux des rangs de référence, et les pros sous contrat.
    On ne mélange jamais les modes : les stats de 1v1 et de 3v3 n'ont rien à voir."""
    df = pd.read_csv("data/stats.csv")
    df = df[df["mode"] == mode]
    rangs = df[df["groupe"].str[0].str.isdigit() & ~df["pro"]]  # groupes "1-or", "2-platine"... sans les pros
    pros = df[df["groupe"] == "pros"]  # les joueurs de pros.py
    return df[~df["pro"]], rangs, pros


def profil_des_rangs(rangs):
    """Moyenne de chaque stat pour chaque rang, du plus bas au plus haut."""
    profil = rangs.groupby("groupe")[list(STATS)].mean()
    profil.index = profil.index.str[2:].str.replace("-", " ").str.title()  # "3-diamant" -> "Diamant"
    return profil


def profil_de(df, joueur):
    """Moyenne de chaque stat pour un joueur."""
    return df[df["joueur"] == joueur][list(STATS)].mean()


def bilan(profil_rangs, profil_moi, profil_pro, pro):
    """Tableau : ta valeur, le rang dont tu es le plus proche, la valeur du pro et l'écart."""
    lignes = []
    for col, nom in STATS.items():
        rang_proche = (profil_rangs[col] - profil_moi[col]).abs().idxmin()
        ecart = (profil_moi[col] - profil_pro[col]) / profil_pro[col] * 100
        lignes.append({"stat": nom, "toi": round(profil_moi[col], 1), "niveau": rang_proche,
                       pro: round(profil_pro[col], 1), "écart au pro": f"{ecart:+.0f} %"})
    return pd.DataFrame(lignes).set_index("stat")


def niveau_estime(tableau, profil_rangs):
    """Le rang qui revient le plus souvent dans la colonne "niveau".
    En cas d'égalité, on garde le plus bas (mode() trierait par ordre alphabétique : "Champion" avant "Or")."""
    ordre = list(profil_rangs.index)  # du plus bas au plus haut
    return min(tableau["niveau"].mode(), key=ordre.index)


def graphique(profil_rangs, profil_moi, profil_pro, joueur, pro):
    """Où le joueur se situe sur l'échelle des rangs, stat par stat."""
    fig, axes = plt.subplots(2, 2, figsize=(10, 6))
    etiquettes = list(profil_rangs.index) + [f"Pro ({pro})"]
    y = list(range(len(etiquettes)))
    for ax, (col, nom) in zip(axes.flat, STATS.items()):
        valeurs = list(profil_rangs[col]) + [profil_pro[col]]
        ax.plot(valeurs[:-1], y[:-1], color=GRIS, linewidth=1, zorder=1)  # l'échelle des rangs
        ax.scatter(valeurs[:-1], y[:-1], s=60, color=GRIS, zorder=2)
        ax.scatter(valeurs[-1], y[-1], s=80, color=ORANGE, zorder=2, edgecolors="white", linewidths=1.5)
        ax.axvline(profil_moi[col], color=BLEU, linewidth=2, zorder=3)
        ax.set_yticks(y, etiquettes)
        ax.set_title(f"{nom} : {joueur} {profil_moi[col]:.1f}", loc="left", color=TEXTE, fontsize=11)
        ax.grid(axis="x", color="#e6e6e6")
        ax.set_axisbelow(True)
        for cote in ("top", "right"):
            ax.spines[cote].set_visible(False)
    fig.suptitle(f"{joueur} (ligne bleue) face aux rangs (gris) et à {pro} (orange)",
                 x=0.01, ha="left", fontsize=13, color=TEXTE)
    fig.tight_layout()
    return fig


# Ce bloc ne s'exécute que si on lance CE fichier (pas quand un autre fichier l'importe)
if __name__ == "__main__":
    df, rangs, pros = charger()
    pro = PRO or pros["joueur"].value_counts().index[0]
    if JOUEUR not in set(df["joueur"]):
        JOUEUR = rangs["joueur"].value_counts().index[0]
        print(f"⚠️  Pas de replays à ton nom : démo avec {JOUEUR}\n")

    profil_rangs, profil_moi, profil_pro = profil_des_rangs(rangs), profil_de(df, JOUEUR), profil_de(pros, pro)
    tableau = bilan(profil_rangs, profil_moi, profil_pro, pro)
    print(f"=== {JOUEUR} ({(df['joueur'] == JOUEUR).sum()} matchs) comparé aux rangs et à {pro} ===")
    print(tableau.to_string(), "\n")
    print(f"Niveau estimé : {niveau_estime(tableau, profil_rangs)}")
    pire = tableau["écart au pro"].str.rstrip(" %").astype(int).idxmin()
    print(f"Plus gros écart avec {pro} : {pire}")

    Path("docs/img").mkdir(parents=True, exist_ok=True)
    graphique(profil_rangs, profil_moi, profil_pro, JOUEUR, pro).savefig("docs/img/comparaison.png", dpi=150)
    print("\n✓ docs/img/comparaison.png")
