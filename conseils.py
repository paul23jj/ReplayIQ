# ReplayIQ - Étape 5 : conseils automatiques
# Lancer : python conseils.py   (après main.py puis stats.py)

# Importer comparaison.py exécute tout le fichier : tableau, graphique, et surtout les profils qu'on réutilise ici.
# shortcut: import qui relance la comparaison à chaque fois ; à ranger dans des fonctions quand on fera l'app web (étape 6)
from comparaison import JOUEUR, STATS, pro, profil_moi, profil_pro, profil_rangs

# Pour chaque stat : le conseil de jeu et le tuto de mécanique à suivre (future bibliothèque de tutos)
CONSEILS = {
    "movement.avg_speed": (
        "Tu joues trop lentement : après chaque touche, repars avec un flip au lieu de rouler, "
        "et ne freine pas pendant ta rotation.",
        "Vitesse : flips de vitesse et wavedash",
    ),
    "movement.percent_supersonic_speed": (
        "Tu perds ton élan : prends les petits boosts sur ton chemin plutôt que de faire un détour "
        "vers les gros en coin, et reste supersonique en revenant en défense.",
        "Trajectoires : ramasser les petits boosts",
    ),
    "boost.bpm": (
        "Tu gardes trop ton boost : dépense-le pour arriver le premier sur la balle, "
        "puis recharge avec les petits boosts.",
        "Gestion du boost",
    ),
    "movement.percent_high_air": (
        "Tu joues presque toujours au sol : les balles hautes sont gratuites pour l'adversaire. "
        "Commence à les contester en l'air.",
        "Aerials : décollage rapide et contrôle en l'air",
    ),
}
assert CONSEILS.keys() == STATS.keys(), "Chaque stat suivie doit avoir son conseil"

# 1. Pour chaque stat : la cible = la moyenne du rang juste au-dessus (ou le pro si tu dépasses déjà le dernier rang)
rangs = list(profil_rangs.index)  # du plus bas au plus haut : Or ... Grand Champion
priorites = []
for col in STATS:
    au_dessus = [r for r in rangs if profil_rangs.loc[r, col] > profil_moi[col]]
    cible_nom, cible = (au_dessus[0], profil_rangs.loc[au_dessus[0], col]) if au_dessus else (pro, profil_pro[col])
    # shortcut: manque en %, qui gonfle les petites stats (1,5 vs 2,5 = 40 %) ; à remplacer par un écart en "nombre de rangs" avec plus de données
    manque = (cible - profil_moi[col]) / cible * 100
    priorites.append((manque, col, cible_nom, cible))

# 2. Les plus gros manques d'abord
priorites.sort(reverse=True)

print(f"\n=== Conseils pour {JOUEUR} ===")
for numero, (manque, col, cible_nom, cible) in enumerate(priorites[:3], start=1):
    conseil, tuto = CONSEILS[col]
    print(f"\n{numero}. {STATS[col]} : {profil_moi[col]:.1f}, objectif {cible:.1f} (niveau {cible_nom}, il te manque {manque:.0f} %)")
    print(f"   👉 {conseil}")
    print(f"   🎓 Tuto : {tuto}")

# 3. Le style du pro : là où tu en es le plus loin, en une phrase
ecarts = {col: (profil_pro[col] - profil_moi[col]) / profil_pro[col] for col in STATS}
plus_loin = max(ecarts, key=ecarts.get)
print(f"\n🎯 Pour jouer comme {pro} : sa plus grosse différence avec toi, c'est « {STATS[plus_loin]} » "
      f"({profil_pro[plus_loin]:.1f} contre {profil_moi[plus_loin]:.1f}).")
