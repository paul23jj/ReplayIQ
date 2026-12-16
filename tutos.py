# ReplayIQ - La bibliothèque de tutos, reliée aux conseils : une stat à améliorer -> une vidéo à son niveau
# Lancer : python tutos.py   -> vérifie que toutes les vidéos existent encore sur YouTube
# Pour ajouter un tuto : une ligne (identifiant YouTube, titre, chaîne, langue, minutes, code d'entraînement ou "").

from comparaison import STATS

BASES, AVANCE = "Les bases", "Pour aller plus loin"

TUTOS = {  # stat -> (thème, {niveau: [vidéos]})
    "movement.avg_speed": ("Aller plus vite", {
        BASES: [("5VfYvHcaio8", "Le wavedash", "SniiperRL", "FR", 6, "")],
        AVANCE: [("9A2a8zRklBU", "Le speedflip", "Deuxca", "FR", 7, "A503-264C-A7EB-D282")],
    }),
    "movement.percent_supersonic_speed": ("Garder son élan", {
        BASES: [("7ykV9klJK6o", "Contrôler sa voiture pour jouer plus vite", "RyanGoldfish", "EN", 13, "")],
        AVANCE: [("B-JhEFxgC7U", "5 astuces pour repartir plus vite", "Virge", "EN", 7, "")],
    }),
    "boost.bpm": ("Gérer son boost", {
        BASES: [("jQA9Ui4BSw4", "Conseils et exercices de boost", "Thanovic", "EN", 5, "")],
        AVANCE: [("edWi_ATGh9A", "Apprendre les lignes de petits boosts", "Kevpert", "EN", 11, "E9CC-EFC9-AE09-B500")],
    }),
    "movement.percent_high_air": ("Jouer en l'air", {
        BASES: [("10jGIo1n8hg", "Le fast aerial", "Virge", "EN", 6, "")],
        AVANCE: [("K5ZqqEujRDk", "Aériennes avancées et air roll", "GommBrother", "FR", 9, "")],
    }),
}
assert TUTOS.keys() == STATS.keys(), "Chaque stat suivie doit avoir ses tutos"


def tutos_pour(stat, objectif):
    """Le thème, le niveau et les vidéos pour une stat, selon le rang visé SUR CETTE STAT (pas le rang du joueur)."""
    theme, niveaux = TUTOS[stat]
    niveau = BASES if objectif in ("Or", "Platine", "Diamant") else AVANCE  # Champion, Grand Champion ou un pro
    return theme, niveau, niveaux[niveau]


if __name__ == "__main__":
    import requests

    assert tutos_pour("boost.bpm", "Platine")[1] == BASES and tutos_pour("boost.bpm", "zen")[1] == AVANCE
    for theme, niveaux in TUTOS.values():
        for code, titre, chaine, *_ in niveaux[BASES] + niveaux[AVANCE]:
            r = requests.get("https://www.youtube.com/oembed", params={"url": f"https://www.youtube.com/watch?v={code}"}, timeout=10)
            ok = r.ok and r.json()["author_name"] == chaine
            print("✓" if ok else "✗ À REMPLACER :", theme, "|", titre, "|", chaine)
