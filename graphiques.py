# ReplayIQ - Étape 3 : graphiques de progression (matplotlib)
# Lancer : python graphiques.py   (après stats.py, qui crée data/stats.csv)

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Sécurité : les pseudos viennent d'inconnus (ballchasing). Sans ça, un pseudo comme "$\x$"
# est lu comme une formule de maths et fait planter le graphique.
plt.rcParams["text.parse_math"] = False

JOUEUR = None         # mets ton pseudo ici ; None = le joueur le plus présent dans les replays
DOSSIER = Path("docs/img")
BLEU, ORANGE = "#257de0", "#f47230"   # couleurs testées lisibles pour les daltoniens
TEXTE, GRIS = "#191919", "#666666"

# Les 4 stats suivies (même choix que stats.py, en plus court)
STATS = {
    "core.score": "Score",
    "boost.percent_zero_boost": "% temps à 0 boost",
    "movement.percent_supersonic_speed": "% temps supersonique",
    "positioning.percent_behind_ball": "% temps derrière la balle",
}

df = pd.read_csv("data/stats.csv", parse_dates=["date"])
df = df[df["mode"] == "3v3"]
joueur = JOUEUR or df["joueur"].value_counts().index[0]
DOSSIER.mkdir(parents=True, exist_ok=True)

# Style commun : grille discrète, pas de cadre inutile
plt.rcParams.update({
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": GRIS, "axes.labelcolor": GRIS, "xtick.color": GRIS, "ytick.color": GRIS,
    "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.8, "axes.axisbelow": True,
    "axes.titlesize": 11, "axes.titlecolor": TEXTE, "font.size": 9,
})

# --- Graphique 1 : progression du joueur, match après match ---
# Une stat = un petit graphique (jamais deux échelles différentes sur le même axe)
matchs = df[df["joueur"] == joueur].sort_values("date").reset_index(drop=True)
x = range(1, len(matchs) + 1)
fig, axes = plt.subplots(2, 2, figsize=(10, 6.5), sharex=True)
for ax, (col, titre) in zip(axes.flat, STATS.items()):
    ax.plot(x, matchs[col], color=BLEU, linewidth=2, zorder=2)
    # Rond plein = victoire, rond vide = défaite (lisible même sans couleur)
    gagne = matchs["victoire"]
    ax.scatter([i for i, g in zip(x, gagne) if g], matchs[col][gagne], s=50, color=BLEU, zorder=3,
               edgecolors="white", linewidths=1.5)
    ax.scatter([i for i, g in zip(x, gagne) if not g], matchs[col][~gagne], s=50, color="white", zorder=3,
               edgecolors=BLEU, linewidths=2)
    moyenne = matchs[col].mean()
    ax.axhline(moyenne, color=GRIS, linewidth=1, linestyle="--", zorder=1)
    ax.set_title(f"{titre}   (moyenne {moyenne:.0f}, en pointillés)", loc="left")
for ax in axes[1]:
    ax.set_xlabel("Match n°")
fig.suptitle(f"Progression de {joueur} sur {len(matchs)} matchs   (● victoire  ○ défaite)",
             x=0.01, ha="left", color=TEXTE, fontsize=13)
fig.tight_layout()
fig.savefig(DOSSIER / "progression.png", dpi=150)
print(f"✓ {DOSSIER / 'progression.png'}  ({joueur})")

# --- Graphique 2 : moyenne en victoire vs en défaite, tous joueurs ---
moyennes = df.groupby("victoire")[list(STATS)].mean()
fig, axes = plt.subplots(1, 4, figsize=(11, 3.6))
for ax, (col, titre) in zip(axes, STATS.items()):
    valeurs = [moyennes.loc[True, col], moyennes.loc[False, col]]
    barres = ax.bar(["Victoire", "Défaite"], valeurs, color=[BLEU, ORANGE], width=0.6,
                    edgecolor="white", linewidth=2)
    ax.bar_label(barres, fmt="%.0f", padding=3, color=TEXTE)  # valeurs écrites = pas besoin de deviner
    ax.set_title(titre, loc="left")
    ax.grid(axis="x", visible=False)
    ax.margins(y=0.15)
fig.suptitle(f"Victoire vs défaite : moyennes sur {df['replay'].nunique()} replays",
             x=0.01, ha="left", color=TEXTE, fontsize=13)
fig.tight_layout()
fig.savefig(DOSSIER / "victoire_defaite.png", dpi=150)
print(f"✓ {DOSSIER / 'victoire_defaite.png'}")
