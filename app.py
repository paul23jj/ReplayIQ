# ReplayIQ - Étape 6 : l'app web (Streamlit)
# Lancer : streamlit run app.py   -> s'ouvre dans le navigateur
# Streamlit relance ce fichier de haut en bas à chaque clic : pas de HTML à écrire.

import re
from pathlib import Path

import matplotlib.pyplot as plt
import streamlit as st

from comparaison import JOUEUR, bilan, charger, graphique, niveau_estime, profil_de, profil_des_rangs
from conseils import priorites

st.set_page_config(page_title="ReplayIQ", layout="centered")


@st.cache_data  # lit le CSV une seule fois, pas à chaque clic
def donnees(date_modif):
    # date_modif ne sert qu'au cache : si stats.csv change (stats.py relancé), on relit le fichier
    return charger()


def texte_brut(txt):
    """Sécurité : neutralise le Markdown d'un pseudo venu de ballchasing (sinon un pseudo
    comme "[clique](https://piege.com)" deviendrait un vrai lien dans la page)."""
    return re.sub(r"([\\`*_{}\[\]()#+\-.!$:|<>~])", r"\\\1", str(txt))


def nombre(x):
    """1234.5 -> "1 234,5" : les chiffres à la française."""
    return f"{x:,.1f}".replace(",", " ").replace(".", ",")


df, rangs, pros = donnees(Path("data/stats.csv").stat().st_mtime)

# --- En-tête ---
st.title("ReplayIQ")
nb_parties = f"{df['replay'].nunique():,}".replace(",", " ")  # 1200 -> "1 200"
st.write(f"Ce que font les joueurs de chaque rang, mesuré sur **{nb_parties} parties classées 3v3** "
         "(Or → Grand Champion, plus des parties de pros). Choisis un joueur, choisis un pro : "
         "tu vois où il en est et ce qu'il devrait bosser en premier.")

# --- Choix du joueur et du pro (dans la barre de gauche) ---
vus = rangs["joueur"].value_counts()
# Joueurs proposés : le mien si j'ai des replays, puis ceux vus dans au moins 3 parties classées
# (si personne n'a 3 parties, on propose tout le monde, pour ne jamais avoir une liste vide)
joueurs = ([JOUEUR] if JOUEUR in set(df["joueur"]) else []) + (list(vus[vus >= 3].index) or list(vus.index))
with st.sidebar:
    st.subheader("Réglages")
    joueur = st.selectbox("Joueur analysé", joueurs, help="Des joueurs croisés dans les parties classées.")
    pro = st.selectbox("Le pro à imiter", list(pros["joueur"].value_counts().index),
                       help="Les conseils visent son style quand tu dépasses déjà tous les rangs.")
    st.caption("Les données viennent de replays publics sur ballchasing.com.")

profil_rangs, profil_moi, profil_pro = profil_des_rangs(rangs), profil_de(df, joueur), profil_de(pros, pro)
tableau = bilan(profil_rangs, profil_moi, profil_pro, pro)

# --- 1. Le verdict ---
st.divider()
col1, col2 = st.columns(2)
col1.metric("Niveau estimé", niveau_estime(tableau, profil_rangs))
col2.metric("Parties analysées", int((df["joueur"] == joueur).sum()))

# --- 2. Les conseils ---
st.subheader("Par quoi commencer")
for numero, p in enumerate(priorites(profil_rangs, profil_moi, profil_pro, pro), start=1):
    with st.container(border=True):
        st.markdown(f"**{numero}. {p['stat']}**")
        # La cible est un rang (la moyenne des Diamant...) ou, au-delà du dernier rang, le pro choisi
        cible = (f"la moyenne en {p['niveau']}" if p["niveau"] in profil_rangs.index
                 else f"celle de {texte_brut(p['niveau'])}")
        st.write(f"{nombre(p['toi'])} en moyenne. Objectif : {nombre(p['objectif'])}, {cible}.")
        st.progress(min(max(p["toi"] / p["objectif"], 0.0), 1.0))  # barre pleine = objectif atteint
        st.write(p["conseil"])
        st.caption(f"À travailler : {p['tuto']}")

# --- 3. Le détail ---
st.subheader(f"Stat par stat, face aux rangs et à {texte_brut(pro)}")
st.caption("Ligne bleue : le joueur. Points gris : la moyenne de chaque rang. Point orange : le pro.")
fig = graphique(profil_rangs, profil_moi, profil_pro, joueur, pro)
st.pyplot(fig)
plt.close(fig)  # sinon chaque clic garde une figure de plus en mémoire
with st.expander("Voir les chiffres exacts"):
    st.dataframe(tableau)

# --- Pied de page ---
st.divider()
st.caption("Projet perso d'un étudiant en IA & Data, joueur de RL. Code source : "
           "[github.com/paul23jj/ReplayIQ](https://github.com/paul23jj/ReplayIQ)")
