# ReplayIQ - Les pros sous contrat : les 24 équipes du Kick-Off RLCS 2027 (Londres, 9-13 décembre 2026)
# Sources : strafe.com (7/12/2026) et rlprocards.com (12/12/2026).
# On repère un pro par son COMPTE (plateforme:identifiant), jamais par son pseudo : tout le monde peut s'appeler "zen".
# Chaque compte a été vérifié : il joue avec ses coéquipiers dans des matchs d'équipe sur ballchasing.
# À mettre à jour à la main après chaque période de transferts (la prochaine finit le 11 janvier 2027).

EQUIPES = {
    "Gentle Mates": {
        "zen": "steam:76561198144145654",
        "Vatira": "steam:76561198960239428",
        "Atow": "steam:76561198289610054",
    },
    "Team Vitality": {
        "nass": "steam:76561198838703744",
        "Oski": "steam:76561198381037239",
        "diaz": "steam:76561198880724484",
    },
    "Karmine Corp": {
        "M0nkey M00n": "steam:76561198823985212",
        "bibbaba": "epic:b033c5d40d6d4dc58938ffce5c25a656",
        "reyyn": "steam:76561198140346624",
    },
    "Ninjas in Pyjamas": {
        "crr": "steam:76561198845948731",
        "prozy": "steam:76561198963825117",
        "stizzy": "steam:76561199047701758",
    },
    "All Gamers Global": {
        "Archie": "steam:76561198843262824",
        "Joyo": "steam:76561198807532049",
        "oaly": "steam:76561198397306747",
    },
    "Man City Esports": {
        "accro": "steam:76561199027001075",
        "rise": "steam:76561198873686308",
        "TempoH": "steam:76561198956605973",
    },
    "Team Heretics": {
        "ajg": "steam:76561199022824414",
        "AtomiK": "steam:76561198879295437",
        "Dorito": "steam:76561198996391380",
    },
    "Geekay Esports": {
        "Seikoo": "steam:76561199013057612",
        "juicy": "steam:76561199013030566",
        "mtzr": "epic:5289682c045e48b8a7173c8d4e34a4d9",
    },
    "Shopify Rebellion": {
        "Firstkiller": "steam:76561198327846028",
        "Atomic": "steam:76561198994386260",
        "Daniel": "steam:76561198799189161",
    },
    "Spacestation Gaming": {
        "reveal": "steam:76561199045907333",
        "zach": "steam:76561199048494276",
        "solar": "steam:76561199040948526",
    },
    "FUT Esports": {
        "CHEESE": "steam:76561199076031564",
        "jstn": "steam:76561198299709908",
        "Lj": "steam:76561198398125000",
    },
    "Gen.G Mobil1 Racing": {
        "BeastMode": "steam:76561198284393407",
        "Chronic": "steam:76561198799226283",
        "Tawk": "steam:76561198381787004",
    },
    "NRG": {
        "2Piece": "steam:76561198802792967",
        "frosty": "steam:76561198351218981",
        "Wahvey": "steam:76561199056379402",
    },
    "M80": {
        "DRUFINHO": "steam:76561198276553458",
        "Joreuz": "steam:76561198974429177",
        "Motta": "steam:76561199056312669",
    },
    "Team Falcons": {
        "Rw9": "steam:76561199017029799",
        "Kiileerrz": "steam:76561198980777579",
        "dralii": "steam:76561199031413358",
    },
    "Twisted Minds": {
        "Nwpo": "steam:76561199019981824",
        "trk511": "steam:76561198994793330",
        "Ghaazi": "steam:76561198300085588",
    },
    "Team Vision": {
        "Trook": "steam:76561198993489087",
        "Nush": "steam:76561199170815325",
        "ops": "steam:76561198129528178",
    },
    "FaZe Clan": {
        "Bemmz": "steam:76561198354196137",
        "crn": "steam:76561198424940809",
        "Lostt": "steam:76561198803799478",
    },
    "FURIA": {
        "yANXNZ": "steam:76561198856200686",
        "swiftt": "steam:76561198984563626",
        "kv1": "steam:76561198804681575",
    },
    "PCS Stride": {
        "droppz": "steam:76561198449710328",
        "suco": "steam:76561198126096484",
        "wisty": "steam:76561198937066432",
    },
    "PWR": {
        "Fibérr": "steam:76561198959074903",
        "gus": "steam:76561199019121536",
        "Fever": "steam:76561198410931886",
    },
    "Wildcard": {
        "bananahead": "steam:76561198969736671",
        "Caleb": "steam:76561198329958930",
        "hntr": "steam:76561198354634618",
    },
    "Wolves Esports": {
        "Kevin": "steam:76561198310026159",
        "Sphinx": "steam:76561198953926134",
        "Catalysm": "steam:76561198130156848",
    },
    "Pioneers": {
        "Sweaty": "steam:76561198965054402",
        "gunz": "steam:76561199014096651",
        "tehqoz": "steam:76561198826433632",
    },
}

# Le même tableau à l'envers, pour retrouver un pro depuis son compte : {compte: (pseudo, équipe)}
PROS = {compte: (pseudo, equipe) for equipe, joueurs in EQUIPES.items() for pseudo, compte in joueurs.items()}
