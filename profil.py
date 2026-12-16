# ReplayIQ - Le profil complet d'un joueur : toutes les stats affichées dans l'app
# La même fonction resume() sert pour un joueur, pour un rang entier ou pour un pro : on compare donc des choses comparables.

# Chaque stat : code -> (nom affiché, unité, décimales, sens)
# sens : +1 = plus haut c'est mieux, -1 = plus bas c'est mieux, 0 = question de style (ni bien ni mal)
FICHES = {
    "Performance": {
        "participation": ("Goal participation", " %", 0, 1),
        "buts": ("Buts / match", "", 2, 1),
        "passes": ("Passes / match", "", 2, 1),
        "arrets": ("Arrêts / match", "", 2, 1),
        "tirs": ("Tirs / match", "", 2, 1),
        "precision": ("Tirs transformés", " %", 0, 1),
        "score": ("Score / match", "", 0, 1),
        "mvp": ("MVP", " %", 0, 1),
        "part_buts": ("Part des buts de l'équipe", " %", 0, 0),
        "encaisses": ("Buts encaissés / match", "", 2, -1),
    },
    "Boost": {
        "bpm": ("Boost utilisé / min", "", 0, 1),
        "boost_moyen": ("Boost moyen en réserve", "", 0, 0),
        "zero_boost": ("Temps à 0 boost", " %", 1, 0),
        "plein_boost": ("Temps à 100 boost", " %", 1, 0),
        "boost_vole": ("Boost volé / match", "", 0, 1),
        "gros_pads": ("Gros boosts / match", "", 1, 0),
        "petits_pads": ("Petits boosts / match", "", 1, 1),
        "gaspille": ("Boost gaspillé (trop-plein) / match", "", 0, 0),
    },
    "Déplacement": {
        "vitesse": ("Vitesse moyenne", "", 0, 1),
        "supersonique": ("Temps supersonique", " %", 1, 1),
        "lent": ("Temps à vitesse lente", " %", 1, -1),
        "au_sol": ("Temps au sol", " %", 1, 0),
        "air_bas": ("Temps en l'air, bas", " %", 1, 0),
        "air_haut": ("Temps en l'air, haut", " %", 1, 1),
        "powerslides": ("Powerslides / match", "", 0, 1),
    },
    "Placement": {
        "derriere_balle": ("Temps derrière la balle", " %", 1, 0),
        "tiers_def": ("Temps dans son tiers", " %", 1, 0),
        "tiers_milieu": ("Temps au milieu", " %", 1, 0),
        "tiers_off": ("Temps dans le tiers adverse", " %", 1, 0),
        "dist_balle": ("Distance à la balle", "", 0, 0),
        "dist_mates": ("Distance aux mates", "", 0, 0),
        "dernier_def": ("Buts pris en dernier défenseur / match", "", 2, -1),
        "demos": ("Démos faites / match", "", 2, 0),
        "demos_subies": ("Démos subies / match", "", 2, 0),
    },
}
# Ces stats n'ont pas de sens sans coéquipier
SANS_1V1 = {"participation", "part_buts", "passes", "dist_mates", "dernier_def", "mvp"}

# Les stats qui sont une simple moyenne d'une colonne de stats.csv
MOYENNES = {
    "buts": "core.goals", "passes": "core.assists", "arrets": "core.saves", "tirs": "core.shots", "score": "core.score",
    "encaisses": "buts_adverses",
    "bpm": "boost.bpm", "boost_moyen": "boost.avg_amount", "zero_boost": "boost.percent_zero_boost",
    "plein_boost": "boost.percent_full_boost", "boost_vole": "boost.amount_stolen",
    "gros_pads": "boost.count_collected_big", "petits_pads": "boost.count_collected_small",
    "gaspille": "boost.amount_overfill",
    "vitesse": "movement.avg_speed", "supersonique": "movement.percent_supersonic_speed",
    "lent": "movement.percent_slow_speed", "au_sol": "movement.percent_ground", "air_bas": "movement.percent_low_air",
    "air_haut": "movement.percent_high_air", "powerslides": "movement.count_powerslide",
    "derriere_balle": "positioning.percent_behind_ball", "tiers_def": "positioning.percent_defensive_third",
    "tiers_milieu": "positioning.percent_neutral_third", "tiers_off": "positioning.percent_offensive_third",
    "dist_balle": "positioning.avg_distance_to_ball", "dist_mates": "positioning.avg_distance_to_mates",
    "dernier_def": "positioning.goals_against_while_last_defender",
    "demos": "demo.inflicted", "demos_subies": "demo.taken",
}


def pourcent(partie, total):
    return partie / total * 100 if total else float("nan")  # nan = "pas calculable" (ex. : aucun tir)


def resume(lignes):
    """Toutes les stats d'un paquet de lignes (une ligne = un joueur dans une partie)."""
    r = {code: lignes[colonne].mean() for code, colonne in MOYENNES.items()}
    # Pour les pourcentages, on divise les TOTAUX : faire la moyenne des % de chaque match
    # donnerait autant de poids à un match gagné 1-0 qu'à un match gagné 8-0
    buts, passes, equipe = lignes["core.goals"].sum(), lignes["core.assists"].sum(), lignes["buts_equipe"].sum()
    r["participation"] = pourcent(buts + passes, equipe)
    r["part_buts"] = pourcent(buts, equipe)
    r["precision"] = pourcent(buts, lignes["core.shots"].sum())
    r["mvp"] = lignes["core.mvp"].mean() * 100
    return r


def fiches(mode):
    """Les stats à afficher pour ce mode."""
    return {titre: {c: f for c, f in stats.items() if mode != "1v1" or c not in SANS_1V1}
            for titre, stats in FICHES.items()}


def ecrire(valeur, unite="", decimales=0):
    """1234.5 -> "1 234,5" : les chiffres à la française. "–" si la stat n'existe pas."""
    if valeur != valeur:  # nan est la seule valeur différente d'elle-même
        return "–"
    return f"{valeur:,.{decimales}f}".replace(",", " ").replace(".", ",") + unite


# Petit test : lancer "python profil.py"
if __name__ == "__main__":
    import pandas as pd
    vide = {c: [0.0, 0.0] for c in MOYENNES.values()}
    t = pd.DataFrame({**vide, "core.goals": [1, 1], "core.assists": [1, 0], "core.shots": [2, 2],
                      "buts_equipe": [2, 4], "core.mvp": [True, False]})
    r = resume(t)
    assert r["participation"] == 50 and r["precision"] == 50 and r["mvp"] == 50 and r["buts"] == 1
    assert ecrire(1234.56, " %", 1) == "1 234,6 %" and ecrire(float("nan")) == "–"
    print("profil.py : tests OK")
