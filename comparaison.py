# ReplayIQ - Étape 4 : se comparer aux rangs et à un pro
# Lancer : python comparaison.py   (après main.py puis stats.py)

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

JOUEUR = "Raélité"   # ton pseudo ; s'il n'est pas dans les replays, on prend un joueur de démo
PRO = None           # le pro auquel tu veux ressembler ; None = le pro le plus présent
BLEU, ORANGE, GRIS, TEXTE = "#257de0", "#f47230", "#9c9c9c", "#191919"

# Les stats qui montent nettement avec le rang (vérifié sur les replays de référence)
STATS = {
    "movement.avg_speed": "Vitesse moyenne",
    "movement.percent_supersonic_speed": "% temps supersonique",
    "boost.bpm": "Boost utilisé / min",
    "movement.percent_high_air": "% temps haut en l'air",
}

df = pd.read_csv("data/stats.csv")

# 1. Profil moyen de chaque rang (on retire les pros et le groupe "moi")
rangs = df[df["groupe"].str[0].str.isdigit() & ~df["pro"]]
profil_rangs = rangs.groupby("groupe")[list(STATS)].mean()
profil_rangs.index = profil_rangs.index.str[2:].str.replace("-", " ").str.title()  # "3-diamant" -> "Diamant"

# 2. Le pro de référence
pros = df[df["pro"]]
pro = PRO or pros["joueur"].value_counts().index[0]
profil_pro = pros[pros["joueur"] == pro][list(STATS)].mean()

# 3. Le joueur analysé (démo tant que tu n'as pas uploadé tes replays)
if JOUEUR not in set(df["joueur"]):
    JOUEUR = rangs["joueur"].value_counts().index[0]
    print(f"⚠️  Pas de replays à ton nom : démo avec {JOUEUR}\n")
moi = df[df["joueur"] == JOUEUR]
profil_moi = moi[list(STATS)].mean()

# 4. Pour chaque stat : de quel rang tu es le plus proche, et ton écart avec le pro
lignes = []
for col, nom in STATS.items():
    rang_proche = (profil_rangs[col] - profil_moi[col]).abs().idxmin()
    ecart = (profil_moi[col] - profil_pro[col]) / profil_pro[col] * 100
    lignes.append({"stat": nom, "toi": round(profil_moi[col], 1), "niveau": rang_proche,
                   pro: round(profil_pro[col], 1), "écart au pro": f"{ecart:+.0f} %"})
bilan = pd.DataFrame(lignes).set_index("stat")
print(f"=== {JOUEUR} ({len(moi)} matchs) comparé aux rangs et à {pro} ===")
print(bilan.to_string(), "\n")

# Niveau global = le rang qui revient le plus souvent dans la colonne "niveau"
print(f"Niveau estimé : {bilan['niveau'].mode()[0]}")
pire = bilan["écart au pro"].str.rstrip(" %").astype(int).idxmin()
print(f"Plus gros écart avec {pro} : {pire}")

# 5. Graphique : où tu te situes sur l'échelle des rangs, stat par stat
fig, axes = plt.subplots(2, 2, figsize=(10, 6))
etiquettes = list(profil_rangs.index) + [f"Pro ({pro})"]
for ax, (col, nom) in zip(axes.flat, STATS.items()):
    y = range(len(etiquettes))
    valeurs = list(profil_rangs[col]) + [profil_pro[col]]
    ax.plot(valeurs[:-1], list(y)[:-1], color=GRIS, linewidth=1, zorder=1)  # l'échelle des rangs
    ax.scatter(valeurs[:-1], list(y)[:-1], s=60, color=GRIS, zorder=2)
    ax.scatter(valeurs[-1], y[-1], s=80, color=ORANGE, zorder=2, edgecolors="white", linewidths=1.5)
    ax.axvline(profil_moi[col], color=BLEU, linewidth=2, zorder=3)
    ax.set_yticks(list(y), etiquettes)
    ax.set_title(f"{nom} : {JOUEUR} {profil_moi[col]:.1f}", loc="left", color=TEXTE, fontsize=11)
    ax.grid(axis="x", color="#e6e6e6")
    ax.set_axisbelow(True)
    for cote in ("top", "right"):
        ax.spines[cote].set_visible(False)
fig.suptitle(f"{JOUEUR} (ligne bleue) face aux rangs (gris) et à {pro} (orange)",
             x=0.01, ha="left", fontsize=13, color=TEXTE)
fig.tight_layout()
Path("docs/img").mkdir(parents=True, exist_ok=True)
fig.savefig("docs/img/comparaison.png", dpi=150)
print("\n✓ docs/img/comparaison.png")
