# ReplayIQ - Étape 5 : conseils automatiques
# Lancer : python conseils.py   (après main.py puis stats.py)
# La fonction priorites() est aussi utilisée par app.py.

from comparaison import JOUEUR, PRO, STATS, charger, profil_de, profil_des_rangs
from tutos import tutos_pour

# Pour chaque stat : le conseil de jeu (les vidéos sont dans tutos.py).
# Il s'affiche de Or à Grand Champion : on dit quoi faire, sans juger le niveau.
CONSEILS = {
    "movement.avg_speed": (
        "Gagne en vitesse : après chaque touche, repars avec un flip au lieu de rouler, "
        "et ne freine pas pendant ta rotation."
    ),
    "movement.percent_supersonic_speed": (
        "Garde ton élan : prends les petits boosts sur ton chemin plutôt que de faire un détour "
        "vers les gros en coin, et reste supersonique en revenant en défense."
    ),
    "boost.bpm": (
        "Utilise plus ton boost : dépense-le pour arriver le premier sur la balle, "
        "puis recharge avec les petits boosts."
    ),
    "movement.percent_high_air": (
        "Va chercher plus de balles hautes : chaque balle que tu laisses retomber "
        "donne du temps à l'adversaire."
    ),
}
assert CONSEILS.keys() == STATS.keys(), "Chaque stat suivie doit avoir son conseil"


def priorites(profil_rangs, profil_moi, profil_pro, pro, nombre=3):
    """Les stats à travailler en premier, du plus gros manque au plus petit."""
    rangs = list(profil_rangs.index)  # du plus bas au plus haut : Or ... Grand Champion
    resultat = []
    for col in STATS:
        # La cible = la moyenne du rang juste au-dessus (ou le pro si tu dépasses déjà le dernier rang)
        au_dessus = [r for r in rangs if profil_rangs.loc[r, col] > profil_moi[col]]
        cible_nom, cible = (au_dessus[0], profil_rangs.loc[au_dessus[0], col]) if au_dessus else (pro, profil_pro[col])
        # shortcut: manque en %, qui gonfle les petites stats (1,5 vs 2,5 = 40 %) ; à remplacer par un écart en "nombre de rangs" avec plus de données
        manque = (cible - profil_moi[col]) / cible * 100
        resultat.append({"stat": STATS[col], "toi": profil_moi[col], "objectif": cible, "niveau": cible_nom,
                         "manque": manque, "conseil": CONSEILS[col], "tutos": tutos_pour(col, cible_nom)})
    resultat = [p for p in resultat if p["manque"] > 0]  # déjà meilleur que la cible : rien à conseiller
    return sorted(resultat, key=lambda p: p["manque"], reverse=True)[:nombre]


if __name__ == "__main__":
    df, rangs, pros = charger()
    pro = PRO or pros["joueur"].value_counts().index[0]
    joueur = JOUEUR if JOUEUR in set(df["joueur"]) else rangs["joueur"].value_counts().index[0]  # sinon démo

    profil_moi, profil_pro = profil_de(df, joueur), profil_de(pros, pro)

    print(f"=== Conseils pour {joueur} (pro de référence : {pro}) ===")
    for numero, p in enumerate(priorites(profil_des_rangs(rangs), profil_moi, profil_pro, pro), start=1):
        print(f"\n{numero}. {p['stat']} : {p['toi']:.1f}, objectif {p['objectif']:.1f} "
              f"(niveau {p['niveau']}, il te manque {p['manque']:.0f} %)")
        print(f"   👉 {p['conseil']}")
        for code, titre, chaine, *_ in p["tutos"][2]:
            print(f"   🎓 Tuto : {titre} ({chaine}) https://www.youtube.com/watch?v={code}")

    # Le style du pro : là où tu en es le plus loin, en une phrase
    ecarts = {col: (profil_pro[col] - profil_moi[col]) / profil_pro[col] for col in STATS}
    plus_loin = max(ecarts, key=ecarts.get)
    print(f"\n🎯 Pour jouer comme {pro} : sa plus grosse différence avec toi, c'est « {STATS[plus_loin]} » "
          f"({profil_pro[plus_loin]:.1f} contre {profil_moi[plus_loin]:.1f}).")
