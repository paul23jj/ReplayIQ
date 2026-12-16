# ReplayIQ - Étape 6 : l'app web (Streamlit)
# Lancer : streamlit run app.py   -> s'ouvre dans le navigateur
# Streamlit relance ce fichier de haut en bas à chaque clic.
# Les calculs sont dans profil.py et comparaison.py, les badges dans icones.py, le style dans style.css.

import time
from collections import deque
from html import escape  # sécurité : tout texte venu de ballchasing (pseudo, map) passe par escape()
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

from comparaison import JOUEUR, charger, profil_des_rangs
from comparaison import STATS as STATS_CONSEILS
from conseils import priorites
from icones import BADGES, LOGO, badge
from modele import entrainer, estimer
from profil import MOYENNES, ecrire, fiches, pourcent, resume
from pros import EQUIPES, PROS
from recherche import Indisponible, ReplayRefuse, chercher, envoyer, parties
from stats import tableau
from tutos import TUTOS

ROSE, DOUX, BORD, FOND = "#ea4c8f", "#9db5b3", "#23454a", "#0a1c1f"  # les mêmes que dans style.css

st.set_page_config(page_title="ReplayIQ", page_icon="static/logo.svg", layout="wide")
st.html(Path("style.css"))


def page(html):
    """Affiche du HTML avec notre style."""
    st.html(f'<div class="riq">{html}</div>')


@st.cache_data  # lit le CSV une seule fois par mode, pas à chaque clic
def donnees(mode, date_modif):
    # date_modif ne sert qu'au cache : si stats.csv change (stats.py relancé), on relit le fichier
    joueurs, rangs, pros = charger(mode)
    par_rang = {groupe[2:].replace("-", " ").title(): resume(lignes) for groupe, lignes in rangs.groupby("groupe")}
    return joueurs, rangs, pros, par_rang


@st.cache_resource  # le modèle de machine learning est entraîné une seule fois par mode
def modele_du_mode(mode, date_modif):
    return entrainer(donnees(mode, date_modif)[1])


# Les recherches sont gardées 1 h : deux visiteurs qui cherchent le même joueur ne coûtent qu'une fois
chercher = st.cache_data(ttl=3600, max_entries=500, show_spinner="Recherche sur ballchasing…")(chercher)
parties = st.cache_data(ttl=3600, max_entries=200, show_spinner="Analyse de ses dernières parties…")(parties)


@st.cache_resource
def envois():
    """L'heure des derniers envois, partagée entre tous les visiteurs : ils utilisent tous ma clé."""
    return deque()


MAX_FICHIERS, MAX_PAR_HEURE = 10, 60


def ajouter(fichiers):
    """Envoie les replays à ballchasing et garde leurs lignes pour la visite en cours."""
    lignes, refus, barre = [], [], st.progress(0.0, "Envoi des replays…")
    for n, fichier in enumerate(fichiers[:MAX_FICHIERS], start=1):
        while envois() and envois()[0] < time.time() - 3600:
            envois().popleft()
        if len(envois()) >= MAX_PAR_HEURE:
            refus.append("Trop d'envois sur le site cette heure-ci : réessaie un peu plus tard.")
            break
        try:
            envois().append(time.time())
            nouvelles = envoyer(fichier.getvalue())
            lignes += nouvelles
            if not nouvelles:
                refus.append(f"{fichier.name} : ce n'est pas une partie classée en 1v1, 2v2 ou 3v3.")
        except ReplayRefuse:
            refus.append(f"{fichier.name} : fichier illisible.")
        except Indisponible:
            refus.append(f"{fichier.name} : ballchasing ne répond pas, réessaie dans quelques minutes.")
        barre.progress(n / min(len(fichiers), MAX_FICHIERS), "Envoi des replays…")
    barre.empty()
    if len(fichiers) > MAX_FICHIERS:
        refus.append(f"Seuls les {MAX_FICHIERS} premiers fichiers ont été pris : renvoie les autres ensuite.")
    if lignes:
        # drop_duplicates : le même replay envoyé deux fois ne compte qu'une fois
        st.session_state.ajouts = pd.concat([st.session_state.get("ajouts"), tableau(lignes)]).drop_duplicates(["replay", "compte"])
        chercher.clear()  # sinon la recherche resterait 1 h sans voir ces nouvelles parties
        modes = tableau(lignes).groupby("mode")["replay"].nunique()
        st.success("Parties ajoutées : " + ", ".join(f"{nb} en {m}" for m, nb in modes.items())
                   + ". Choisis ce mode, puis ton pseudo dans la liste.")
    if refus:
        st.text("\n".join(refus))  # st.text : un nom de fichier n'est jamais lu comme du HTML ou du Markdown


def resume_comptes(lignes):
    """Une ligne par compte : son pseudo, son nombre de parties et son dernier rang connu."""
    return lignes.sort_values("date").groupby("compte").agg(
        pseudo=("joueur", "last"), parties=("replay", "nunique"),
        rang=("rang", "last")).fillna({"rang": ""})  # "last" saute les cases vides : c'est le dernier rang CONNU


# --- En-tête et réglages (tout ce qui est en dessous suit ces 3 choix) ---
entete = st.empty()
c1, c2, c3, c4 = st.columns([1.2, 1.7, 2, 1.7])
mode = c1.segmented_control("Mode compétitif", ["1v1", "2v2", "3v3"], default="2v2", required=True)
df, rangs, pros, par_rang = donnees(mode, Path("data/stats.csv").stat().st_mtime)

nb_parties = len(set(rangs["replay"]) | set(pros["replay"]))
with entete:
    page(f'<div class="marque">{LOGO}<b>ReplayIQ</b><span>Revois ton jeu, rang par rang. '
         f'{ecrire(nb_parties)} parties classées en {mode}, de Or aux pros sous contrat.</span></div>')

with st.expander("Ajoute tes replays"), st.form("ajout", clear_on_submit=True, border=False):
    fichiers = st.file_uploader(f"Tes fichiers .replay ({MAX_FICHIERS} à la fois)", type="replay", accept_multiple_files=True, max_upload_size=10)
    page('<p class="note">Tu les trouves sur ton PC dans Documents / My Games / Rocket League / TAGame, dossier Demos ou DemosEpic. '
         'En jeu, pense à sauvegarder le replay avant de quitter le match.<br>'
         'Tes replays seront <b>publics</b> sur ballchasing.com, avec le pseudo de tous les joueurs de la partie.</p>')
    if st.form_submit_button("Publier et analyser", type="primary") and fichiers:
        ajouter(fichiers)

# On choisit un COMPTE et pas un pseudo : deux joueurs peuvent avoir le même pseudo
toutes = pd.concat([df, pros])
ajouts = st.session_state.get("ajouts")
ajouts = ajouts[ajouts["mode"] == mode] if ajouts is not None else toutes.iloc[:0]
toutes = pd.concat([toutes, ajouts]).drop_duplicates(["replay", "compte"])
infos = resume_comptes(toutes)
est_pro = infos.index.isin(pros["compte"])
amateurs = infos[~est_pro].sort_values("parties", ascending=False)
moi = list(amateurs.index[amateurs["pseudo"] == JOUEUR])
choix = moi + [c for c in amateurs.index[amateurs["parties"] >= 3] if c not in moi]
choix_pros = [c for equipe in EQUIPES.values() for c in equipe.values() if c in infos.index]


def nom_joueur(compte):
    i = infos.loc[compte]
    return f"{i['pseudo']} · {PROS[compte][1] if compte in PROS else i['rang'] or 'rang inconnu'} · {i['parties']} parties"


# Recherche en direct : on remplace la liste d'exemples par les comptes trouvés sur ballchasing
pseudo_cherche = c2.text_input("Cherche ton pseudo", max_chars=40, placeholder="Ton pseudo, puis Entrée").strip()
trouves, message = {}, ""
if len(pseudo_cherche) >= 2:
    try:
        trouves = chercher(pseudo_cherche, mode)
        message = "" if trouves else (
            f"Aucune partie classée en {mode} trouvée pour « {escape(pseudo_cherche)} ». Essaie un autre mode, ou clique sur « Ajoute tes replays ». "
            "En attendant, voici un joueur d'exemple.")
    except Indisponible:
        message = "La recherche est saturée pour le moment, réessaie dans quelques minutes. En attendant, voici un joueur d'exemple."

if trouves:
    joueur = c3.selectbox("Compte trouvé", list(trouves), format_func=lambda c: f"{trouves[c][0]} · {c.split(':')[0]} · vu dans {len(trouves[c][1])} parties")
else:
    # Les joueurs des replays ajoutés d'abord : celui qu'on retrouve dans le plus de parties est sûrement le visiteur
    ajoutes = list(ajouts["compte"].value_counts().index)
    ajoutes.sort(key=lambda c: infos.loc[c, "pseudo"].lower() != pseudo_cherche.lower())
    if ajoutes:
        message = ""
    joueur = c3.selectbox("Choisis ton pseudo" if ajoutes else "Ou un joueur d'exemple",
                          list(dict.fromkeys(ajoutes + choix + choix_pros)), format_func=nom_joueur)
pro = c4.selectbox("Comparer au pro", choix_pros, format_func=lambda c: f"{PROS[c][0]} · {PROS[c][1]}",
                   help="Les joueurs des 24 équipes du Kick-Off RLCS 2027.")

if trouves:
    try:
        toutes = pd.concat([toutes, parties(joueur, trouves[joueur][1])]).drop_duplicates(["replay", "compte"])
    except Indisponible:
        message = "Ballchasing limite les demandes en ce moment : réessaie dans quelques minutes."
    infos = resume_comptes(toutes)
if message:
    page(f'<p class="note alerte">{message}</p>')
if joueur not in infos.index:  # trouvé, mais ses parties n'ont pas pu être lues
    st.stop()

lignes = toutes[toutes["compte"] == joueur].sort_values("date", ascending=False)
lignes_pro = pros[pros["compte"] == pro]
stats, stats_pro = resume(lignes), resume(lignes_pro)
pseudo, rang, nom_pro = infos.loc[joueur, "pseudo"], infos.loc[joueur, "rang"], PROS[pro][0]

profil_rangs = profil_des_rangs(rangs)
profil_moi, profil_pro = lignes[list(STATS_CONSEILS)].mean(), lignes_pro[list(STATS_CONSEILS)].mean()
estime = estimer(modele_du_mode(mode, Path("data/stats.csv").stat().st_mtime), lignes)

# Le rang de référence : le vrai rang du joueur ("Diamant II" -> "Diamant"), sinon le rang estimé
rang_base = next((r for r in par_rang if rang == r or rang.rpartition(" ")[0] == r), None)
reference = rang_base or ("Grand Champion" if rang == "Supersonic Legend" or joueur in PROS else estime)

# --- Le bandeau du joueur ---
bobine = lignes.head(60).iloc[::-1]  # de la plus ancienne à la plus récente, comme une barre de lecture
victoires = int(lignes["victoire"].sum())
date_fr = lambda d: "/".join(reversed(d[:10].split("-")))  # 2026-12-14 -> 14/12/2026
equipe = f"{PROS[joueur][1]} · " if joueur in PROS else ""
page(f"""<div class="bandeau">{badge(rang or estime, 72)}
<div class="qui"><h2>{escape(pseudo)}</h2>
<p class="sous">{equipe}{escape(rang) if rang else f"Rang inconnu, joue comme un {estime}"} · dernière partie le {date_fr(lignes["date"].iloc[0])}</p></div>
<div class="chiffre"><small>Parties analysées</small><strong>{len(lignes)}</strong></div>
<div class="chiffre"><small>Victoires</small><strong>{ecrire(victoires / len(lignes) * 100, " %")}</strong></div>
<div class="chiffre"><small>Bilan</small><strong>{victoires}V {len(lignes) - victoires}D</strong></div>
<div class="chiffre"><small>Niveau estimé</small><strong>{estime}</strong></div></div>
<div class="bobine">{"".join(f'<i class="{"v" if v else ""}" title="{date_fr(d)} : {"victoire" if v else "défaite"}"></i>' for v, d in zip(bobine["victoire"], bobine["date"]))}</div>
<div class="legende"><span>Ses {len(bobine)} dernières parties : barre haute = victoire, barre basse = défaite</span><span>la plus récente à droite</span></div>""")
if len(lignes) < 10:
    page(f'<p class="note">Seulement {len(lignes)} parties en {mode} pour ce joueur : ses moyennes peuvent encore beaucoup bouger.</p>')


def ecart(valeur, repere, unite, decimales, sens):
    """La petite ligne sous chaque stat : où on est par rapport à la moyenne du rang."""
    if valeur != valeur or repere != repere:
        return "<em>pas assez de données</em>"
    diff = valeur - repere
    couleur = "" if sens == 0 or round(diff, decimales) == 0 else ("bien" if diff * sens > 0 else "mal")
    fleche = "=" if round(diff, decimales) == 0 else ("▲" if diff > 0 else "▼")
    return f'<em class="{couleur}">{fleche} {ecrire(abs(diff), " pts" if unite else "", decimales)}</em> <em>vs {reference}</em>'


def piste(code, unite, dec):
    """La barre de lecture : un trait par rang, un losange pour le pro, le curseur rose pour le joueur."""
    reperes = {r: v[code] for r, v in par_rang.items()}
    valeurs = [v for v in [*reperes.values(), stats[code], stats_pro[code]] if v == v]  # v == v : on enlève les nan
    bas, etendue = min(valeurs), (max(valeurs) - min(valeurs)) or 1
    place = lambda v: f"left:{(v - bas) / etendue * 100:.1f}%"
    html = "".join(f'<s style="{place(v)};background:{BADGES[r][0]}" title="{r} : {ecrire(v, unite, dec)}"></s>'
                   for r, v in reperes.items() if v == v)
    if stats_pro[code] == stats_pro[code]:
        html += f'<u style="{place(stats_pro[code])}" title="{nom_pro} : {ecrire(stats_pro[code], unite, dec)}"></u>'
    if stats[code] == stats[code]:
        html += f'<b style="{place(stats[code])}" title="{escape(pseudo)} : {ecrire(stats[code], unite, dec)}"></b>'
    return f'<div class="piste">{html}</div>'


def videos(liste):
    """Les liens vers les tutos, avec la miniature chargée depuis YouTube (plus léger qu'un lecteur intégré)."""
    return "".join(f'<a class="tuto" href="https://www.youtube.com/watch?v={code}" target="_blank" rel="noopener">'
                   f'<img src="https://i.ytimg.com/vi/{code}/mqdefault.jpg" alt="" loading="lazy" referrerpolicy="no-referrer"><div><b>▶ {titre}</b>'
                   f'<span>{chaine} · {langue} · {minutes} min{f"<br>Entraînement {pack}" if pack else ""}</span></div></a>'
                   for code, titre, chaine, langue, minutes, pack in liste)


o_stats, o_conseils, o_compare, o_parties, o_tutos = st.tabs(["Stats", "Conseils", "Face aux rangs et au pro", "Parties", "Tutos"])

# --- Onglet 1 : toutes les stats ---
with o_stats:
    page(f'<div class="cles"><span><b></b>{escape(pseudo)}</span><span><u></u>{nom_pro}</span>'
         + "".join(f'<span><s style="background:{BADGES[r][0]}"></s>moyenne {r}</span>' for r in par_rang) + '</div>')
    for titre, contenu in fiches(mode).items():
        st.subheader(titre)
        html = ""
        for code, (nom, unite, dec, sens) in contenu.items():
            html += (f'<div class="carte"><small>{nom}</small><strong>{ecrire(stats[code], unite, dec)}</strong>'
                     f'{piste(code, unite, dec)}{ecart(stats[code], par_rang[reference][code], unite, dec, sens)}</div>')
        page(f'<div class="grille">{html}</div>')
    page(f'<p class="note">▲ et ▼ : écart avec la moyenne des {reference} en {mode}. Vert = mieux, orange = moins bien, '
         'gris = question de style.' + ('' if mode == "1v1" else
         ' La goal participation, c\'est la part des buts de ton équipe que tu as marqués ou passés.') + '</p>')

# --- Onglet 2 : les conseils ---
with o_conseils:
    liste = priorites(profil_rangs, profil_moi, profil_pro, nom_pro)
    html = ""
    codes = {colonne: code for code, colonne in MOYENNES.items()}  # "boost.bpm" -> "bpm"
    for numero, p in enumerate(liste, start=1):
        code = codes[next(c for c, nom in STATS_CONSEILS.items() if nom == p["stat"])]
        cible = f"la moyenne en {p['niveau']}" if p["niveau"] in profil_rangs.index else f"celle de {p['niveau']}"
        html += (f'<div class="conseil"><b>{numero}</b><div><h4>{p["stat"]}</h4>'
                 f'<span class="but">{ecrire(p["toi"], "", 1)} en moyenne. Objectif : {ecrire(p["objectif"], "", 1)}, {cible}.</span>'
                 f'{piste(code, "", 1)}'
                 f'<p>{p["conseil"]}</p>{videos([p["tuto"]])}</div></div>')
    page(html or f'<p class="note">Rien à signaler : {escape(pseudo)} fait mieux que tous les rangs et que {nom_pro} sur ces stats.</p>')

# --- Onglet 3 : le tableau complet, rang par rang ---
with o_compare:
    entetes = "".join(f"<th>{badge(r, 26)}{r}</th>" for r in par_rang)
    for titre, contenu in fiches(mode).items():
        html = ""
        for code, (nom, unite, dec, _) in contenu.items():
            # Le rang le plus proche, seulement si la stat évolue vraiment avec le rang (toujours en hausse ou toujours en baisse)
            valeurs = [v[code] for v in par_rang.values()]
            suit_le_rang = valeurs in (sorted(valeurs), sorted(valeurs, reverse=True)) and code not in ("mvp", "part_buts")
            proche = min(par_rang, key=lambda r: abs(par_rang[r][code] - stats[code])) if suit_le_rang else None
            html += (f'<tr><td>{nom}</td><td class="moi">{ecrire(stats[code], unite, dec)}</td>'
                     + "".join(f'<td class="{"proche" if r == proche else ""}">{ecrire(v[code], unite, dec)}</td>' for r, v in par_rang.items())
                     + f'<td class="pro">{ecrire(stats_pro[code], unite, dec)}</td></tr>')
        st.subheader(titre)
        page(f'<div class="defile"><table><thead><tr><th>Stat</th><th>{escape(pseudo)}</th>{entetes}<th>{nom_pro}</th></tr></thead>'
             f'<tbody>{html}</tbody></table></div>')
    page(f'<p class="note">Case colorée : le rang dont {escape(pseudo)} est le plus proche, pour les stats qui évoluent avec le rang. Les stats de {nom_pro} viennent de '
         f'{len(lignes_pro)} parties classées en {mode}, la plus récente du {date_fr(lignes_pro["date"].max())}.</p>')

# --- Onglet 4 : partie par partie ---
with o_parties:
    noms = {c: f[0].replace(" / match", "") for s in fiches(mode).values() for c, f in s.items() if c in MOYENNES}
    stat = st.selectbox("Stat à suivre", list(noms), index=list(noms).index("score"), format_func=noms.get)
    courbe = pd.DataFrame({"Partie": range(1, len(lignes) + 1), "valeur": lignes[MOYENNES[stat]].iloc[::-1].values,
                           "Date": [date_fr(d) for d in lignes["date"].iloc[::-1]],
                           "Résultat": ["Victoire" if v else "Défaite" for v in lignes["victoire"].iloc[::-1]]})
    base = alt.Chart(courbe).encode(
        x=alt.X("Partie:Q", title="Partie (de la plus ancienne à la plus récente)", axis=alt.Axis(tickMinStep=1, grid=False, format="d")),
        y=alt.Y("valeur:Q", title=noms[stat]),
        tooltip=[alt.Tooltip("valeur:Q", title=noms[stat], format=".1f"), "Résultat:N", "Date:N"])
    repere = alt.Chart(pd.DataFrame({"y": [par_rang[reference][stat]]})).mark_rule(color=DOUX, strokeDash=[5, 4]).encode(y="y:Q")
    points = base.mark_circle(size=90, color=ROSE, opacity=1, stroke=FOND, strokeWidth=2)
    zones = base.mark_circle(size=600, opacity=0)  # zone invisible plus large : plus facile à viser avec la souris
    st.altair_chart((repere + base.mark_line(color=ROSE, strokeWidth=2) + points + zones)
                    .properties(height=280).configure_axis(gridColor=BORD, domainColor=BORD, labelColor=DOUX, titleColor=DOUX))
    page(f'<p class="note">Pointillés : la moyenne des {reference}.</p>')

    equipe_utile = mode != "1v1"
    html = ""
    for _, m in lignes.head(50).iterrows():
        gagne = m["victoire"]
        part = pourcent(m["core.goals"] + m["core.assists"], m["buts_equipe"])
        html += (f'<tr><td><span class="res {"v" if gagne else "d"}">{"Victoire" if gagne else "Défaite"}</span></td>'
                 f'<td>{int(m["buts_equipe"])} - {int(m["buts_adverses"])}</td><td class="g">{escape(m["map"]) if isinstance(m["map"], str) else "–"}</td><td>{date_fr(m["date"])}</td>'
                 + "".join(f"<td>{ecrire(m[c])}</td>" for c in ("core.score", "core.goals", "core.assists", "core.saves", "core.shots"))
                 + (f'<td>{ecrire(part, " %")}</td>' if equipe_utile else "") + f'<td>{ecrire(m["movement.avg_speed"])}</td></tr>')
    page('<div class="defile"><table><thead><tr><th>Résultat</th><th>Match</th><th class="g">Map</th><th>Date</th><th>Score</th><th>Buts</th>'
         '<th>Passes</th><th>Arrêts</th><th>Tirs</th>' + ("<th>Goal part.</th>" if equipe_utile else "") + f"<th>Vitesse</th></tr></thead><tbody>{html}</tbody></table></div>")

# --- Onglet 5 : tous les tutos ---
with o_tutos:
    categorie = st.pills("Catégorie", ["Toutes", *TUTOS], default="Toutes")
    for theme, niveaux in TUTOS.items():
        if categorie in (theme, "Toutes", None):  # None : on a recliqué sur la pastille active, plus rien n'est choisi
            st.subheader(theme)
            page('<div class="duo">' + "".join(f"<div><small>{niveau}</small>{videos(liste)}</div>" for niveau, liste in niveaux.items()) + "</div>")
    page('<p class="note">Ces vidéos appartiennent à leurs créateurs, elles s\'ouvrent sur YouTube. '
         'Les codes d\'entraînement se tapent dans le jeu : Entraînement, puis Packs personnalisés.</p>')

# --- Pied de page ---
st.divider()
page('<p class="note">Projet perso d\'un étudiant en IA &amp; Data, joueur de RL. Données : replays publics de ballchasing.com. '
     'Code : <a href="https://github.com/paul23jj/ReplayIQ" target="_blank">github.com/paul23jj/ReplayIQ</a>. '
     'Projet indépendant, sans lien avec Epic Games ni Psyonix.</p>')
