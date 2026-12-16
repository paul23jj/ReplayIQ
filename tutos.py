# ReplayIQ - La bibliothèque de tutos : rangée par catégorie pour l'onglet Tutos, et reliée aux conseils
# Lancer : python tutos.py   -> vérifie que toutes les vidéos existent encore sur YouTube
# Pour ajouter un tuto : une ligne (identifiant YouTube, titre, chaîne, langue, minutes, code d'entraînement ou "").

from comparaison import STATS

BASES, AVANCE = "Les bases", "Pour aller plus loin"

TUTOS = {  # catégorie -> {niveau: [vidéos]}
    "Recoveries et vitesse": {
        BASES: [
            ("YbJxqd2lZIY", "Le half flip", "KOURØS", "FR", 3, ""),
            ("5VfYvHcaio8", "Le wavedash", "SniiperRL", "FR", 6, ""),
            ("FtgzgYhApuU", "Le half flip en détail", "SpookyLuke", "EN", 9, ""),
            ("7ykV9klJK6o", "Contrôler sa voiture pour jouer plus vite", "RyanGoldfish", "EN", 13, ""),
        ],
        AVANCE: [
            ("9A2a8zRklBU", "Le speedflip", "Deuxca", "FR", 7, "A503-264C-A7EB-D282"),
            ("B-JhEFxgC7U", "5 astuces pour repartir plus vite", "Virge", "EN", 7, "8266-0523-2BC2-4AEC"),
            ("gDfm4zPwVZw", "Walldash, zapdash et wavedash", "Kevpert", "EN", 16, ""),
        ],
    },
    "Mécaniques aériennes": {
        BASES: [
            ("10jGIo1n8hg", "Le fast aerial", "Virge", "EN", 7, "F6D6-E749-4D17-484D"),
            ("j9FcghNhaug", "Apprendre l'air roll", "Dadamx", "FR", 6, ""),
            ("mY_x7UW-XuA", "Air roll : réglages et utilité", "BANANACYG", "FR", 12, ""),
            ("wB3gDh_fLWI", "Le guide de l'air roll", "Thanovic", "EN", 12, ""),
        ],
        AVANCE: [
            ("K5ZqqEujRDk", "Aériennes avancées et air roll", "GommBrother", "FR", 9, ""),
            ("3mUlpq9aSf8", "L'air roll dynamique", "Damosgore", "FR", 11, ""),
            ("bmYhiepijEM", "Le flip reset", "Yanski", "FR", 12, ""),
            ("9C5w8mzy6q4", "Le flip reset, de débutant à avancé", "Wayton Pilkin", "EN", 12, "1F27-4030-7FDE-B4D5"),
            ("C-JdOEzEyEY", "Air dribble et flip reset", "James RL", "EN", 11, "778B-6F58-0711-5D1A"),
        ],
    },
    "Jeu au sol": {
        BASES: [
            ("-LwI78peQho", "Dribbles et opportunités", "KOURØS", "FR", 6, ""),
            ("576yfVb3MUM", "Le dribble pour grands débutants", "Wayton Pilkin", "EN", 11, "6F35-CE3B-ABCB-FE13"),
            ("noLjmDoAq1s", "Dribbles et premiers flicks", "Kevpert", "EN", 20, ""),
        ],
        AVANCE: [
            ("7edGfxGZKoM", "Les flicks en 3 minutes", "Dingle", "EN", 3, "D612-7256-B0AD-84A9"),
            ("ZWdheraunb4", "Le guide complet des flicks", "Wayton Pilkin", "EN", 13, ""),
        ],
    },
    "Tirs": {
        BASES: [
            ("-TSOvHj8s2U", "Les power shots", "Thanovic", "EN", 4, "D6F1-774C-38CD-98C0"),
            ("7KBxoXvrluw", "Tirer fort et précis", "Virge", "EN", 9, "89A8-606C-B866-EF30"),
        ],
        AVANCE: [
            ("KldJG78wNBU", "Ce qui rend un tir efficace", "Wayton Pilkin", "EN", 11, "0274-95F1-C1BD-2AA6"),
            ("QGJrOhQ7QVo", "4 exercices de précision et de puissance", "FlowStateGG", "EN", 11, "4912-A5C9-9A56-555D"),
        ],
    },
    "Défense": {
        BASES: [
            ("YQIV8bvFVD4", "La shadow defense", "Dric-c RL", "FR", 4, ""),
            ("2aZA-NCRRgI", "Défendre en dernier homme", "SunlessKhan", "EN", 8, "5CCE-FB29-7B05-A0B1"),
        ],
        AVANCE: [
            ("Krjjbv5BFSA", "Défendre sur le backboard", "Alexian", "FR", 12, "D1A8-0CDB-808C-29A2"),
            ("vl5CojF2wDs", "Défendre comme un pro", "Thanovic", "EN", 8, "5CCE-FB29-7B05-A0B1"),
        ],
    },
    "Placement et rotations": {
        BASES: [
            ("JjLazekB_Os", "Stratégie et placement en 2v2", "KOURØS", "FR", 5, ""),
            ("1dhJdxqHCHY", "La rotation, de Platine à Diamant", "BANANACYG", "FR", 16, ""),
            ("xiHHbvhRNBU", "Le guide des rotations", "Thanovic", "EN", 10, ""),
        ],
        AVANCE: [
            ("VQ40pPttIdY", "Les rotations en 2v2 par un top 100", "Hazo", "EN", 20, ""),
            ("NQ_6o67_1ec", "Se placer en 2v2 niveau Grand Champion", "GooseMonkey10", "EN", 15, ""),
        ],
    },
    "Boost": {
        BASES: [("jQA9Ui4BSw4", "Conseils et exercices de boost", "Thanovic", "EN", 5, "")],
        AVANCE: [
            ("edWi_ATGh9A", "Apprendre les lignes de petits boosts", "Kevpert", "EN", 11, "E9CC-EFC9-AE09-B500"),
            ("gcyo1knrdSU", "Gérer son boost et la pression", "GamersRdy", "EN", 8, ""),
        ],
    },
    "Kickoffs": {
        BASES: [("g4-4nF_DZGo", "Le kickoff depuis chaque position", "Virge", "EN", 13, "")],
        AVANCE: [
            ("xNGOxOJ_C6c", "Kickoffs : speedflip, wavedash et Mawkzy", "Yanski", "FR", 20, "A503-264C-A7EB-D282"),
            ("bbGCHl0-aiQ", "Tous les kickoffs de haut niveau", "D87", "EN", 16, ""),
        ],
    },
}
VIDEOS = {v[0]: v for niveaux in TUTOS.values() for liste in niveaux.values() for v in liste}  # identifiant -> vidéo

PAR_STAT = {  # stat suivie par les conseils -> la vidéo à proposer pour chaque niveau
    "movement.avg_speed": {BASES: "5VfYvHcaio8", AVANCE: "9A2a8zRklBU"},
    "movement.percent_supersonic_speed": {BASES: "7ykV9klJK6o", AVANCE: "B-JhEFxgC7U"},
    "boost.bpm": {BASES: "jQA9Ui4BSw4", AVANCE: "edWi_ATGh9A"},
    "movement.percent_high_air": {BASES: "10jGIo1n8hg", AVANCE: "K5ZqqEujRDk"},
}
assert PAR_STAT.keys() == STATS.keys(), "Chaque stat suivie doit avoir ses tutos"


def tuto_pour(stat, objectif):
    """La vidéo pour une stat, selon le rang visé SUR CETTE STAT (pas le rang du joueur)."""
    niveau = BASES if objectif in ("Or", "Platine", "Diamant") else AVANCE  # Champion, Grand Champion ou un pro
    return VIDEOS[PAR_STAT[stat][niveau]]


if __name__ == "__main__":
    import requests

    assert tuto_pour("boost.bpm", "Platine")[0] == "jQA9Ui4BSw4" and tuto_pour("boost.bpm", "zen")[0] == "edWi_ATGh9A"
    for code, titre, chaine, *_ in VIDEOS.values():
        r = requests.get("https://www.youtube.com/oembed", params={"url": f"https://www.youtube.com/watch?v={code}"}, timeout=10)
        ok = r.ok and r.json()["author_name"].strip() == chaine
        print("✓" if ok else "✗ À REMPLACER :", titre, "|", chaine)
