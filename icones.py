# ReplayIQ - Les badges de rang, dessinés en SVG (une image décrite avec du texte)
# Ce sont des dessins originaux : les icônes officielles du jeu appartiennent à Epic/Psyonix.

from base64 import b64encode
from pathlib import Path

# Le logo de ReplayIQ : un bouton lecture dans un Q
LOGO = (f'<img src="data:image/svg+xml;base64,{b64encode(Path("static/logo.svg").read_bytes()).decode()}" '
        'width="42" height="42" alt="Logo ReplayIQ">')

# Rang -> (couleur claire, couleur foncée, forme). La forme change aussi : on ne se fie pas qu'à la couleur.
CERCLE = "M32 6a24 24 0 1 0 .01 0z"
ECU = "M32 4 54 12v18c0 14-9 22-22 28C19 52 10 44 10 30V12z"
HEXAGONE = "M32 4 55 17v27L32 57 9 44V17z"
LOSANGE = "M32 3 58 30 32 58 6 30z"
AILES = "M32 5 42 14 61 10 54 34 43 46 32 58 21 46 10 34 3 10 22 14z"
COURONNE = "M32 3 40 14 50 5 52 15 62 12 54 34 43 46 32 59 21 46 10 34 2 12 12 15 14 5 24 14z"
ETOILE = "M32 2 40 20 60 14 50 31 61 47 41 44 32 61 23 44 3 47 14 31 4 14 24 20z"
BADGES = {
    "Bronze": ("#c98a5b", "#7a4a28", CERCLE),
    "Argent": ("#c3cad4", "#6d7785", CERCLE),
    "Or": ("#f2c84b", "#96700f", ECU),
    "Platine": ("#6fd6dc", "#1f7a86", HEXAGONE),
    "Diamant": ("#5b9dff", "#1c4fa8", LOSANGE),
    "Champion": ("#b98aff", "#5e2fb0", AILES),
    "Grand Champion": ("#ff7a6b", "#a3231c", COURONNE),
    "Supersonic Legend": ("#ffffff", "#b05ad6", ETOILE),
}
NIVEAUX = {"I": 1, "II": 2, "III": 3}


def badge(rang, taille=40):
    """"Diamant II" -> une balise <img> avec le badge Diamant et 2 barres. "Diamant" seul -> pas de barre."""
    nom, _, fin = rang.rpartition(" ")
    barres = NIVEAUX.get(fin, 0)
    if not barres:
        nom = rang
    if nom not in BADGES:  # rang inconnu : pas d'image plutôt qu'une erreur
        return ""
    clair, fonce, forme = BADGES[nom]
    traits = "".join(
        f'<rect x="{32 - barres * 5 + i * 10 + 1.5}" y="22" width="7" height="18" rx="2" fill="#fff" '
        f'stroke="{fonce}" stroke-width="1.5"/>' for i in range(barres))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x2="0" y2="1">'
           f'<stop stop-color="{clair}"/><stop offset="1" stop-color="{fonce}"/></linearGradient></defs>'
           f'<path d="{forme}" fill="url(#g)" stroke="{clair}" stroke-width="3" stroke-linejoin="round"/>{traits}</svg>')
    # nom vient de BADGES (texte à nous), donc sans risque dans la page
    texte = f"{nom} {fin}" if barres else nom
    return (f'<img src="data:image/svg+xml;base64,{b64encode(svg.encode()).decode()}" '
            f'width="{taille}" height="{taille}" alt="{texte}" title="{texte}">')


if __name__ == "__main__":
    assert badge("Diamant II").count("<img") == 1 and 'alt="Diamant II"' in badge("Diamant II")
    assert 'alt="Grand Champion"' in badge("Grand Champion") and badge("n'importe quoi") == ""
    print("icones.py : tests OK")
