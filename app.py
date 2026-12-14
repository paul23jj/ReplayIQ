# ReplayIQ - Étape 6 : l'app web (Streamlit)
# Lancer : streamlit run app.py   -> s'ouvre dans le navigateur
# Streamlit relance ce fichier de haut en bas à chaque clic : pas de HTML à écrire.

import re
from pathlib import Path

import matplotlib.pyplot as plt
import streamlit as st

from comparaison import JOUEUR, bilan, charger, graphique, niveau_estime, profil_de, profil_des_rangs
from conseils import priorites

st.set_page_config(page_title="ReplayIQ", page_icon="🎯")


@st.cache_data  # lit le CSV une seule fois, pas à chaque clic
def donnees(date_modif):
    # date_modif ne sert qu'au cache : si stats.csv change (stats.py relancé), on relit le fichier
    return charger()


def texte_brut(txt):
    """Sécurité : neutralise le Markdown d'un pseudo venu de ballchasing (sinon un pseudo
    comme "[clique](https://piege.com)" deviendrait un vrai lien dans la page)."""
    return re.sub(r"([\\`*_{}\[\]()#+\-.!$:|<>~])", r"\\\1", str(txt))


df, rangs, pros = donnees(Path("data/stats.csv").stat().st_mtime)

st.title("🎯 ReplayIQ")
st.caption("Ton coach : on compare tes replays à chaque rang et au pro de ton choix.")

# --- Choix du joueur et du pro (dans la barre de gauche) ---
# Joueurs proposés : toi si tu as des replays, puis les joueurs vus dans au moins 3 parties classées
vus = rangs["joueur"].value_counts()
# (si personne n'a 3 parties, on propose tous les joueurs classés, pour ne jamais avoir une liste vide)
joueurs = ([JOUEUR] if JOUEUR in set(df["joueur"]) else []) + (list(vus[vus >= 3].index) or list(vus.index))
joueur = st.sidebar.selectbox("Joueur analysé", joueurs)
pro = st.sidebar.selectbox("Pro dont tu veux le style", list(pros["joueur"].value_counts().index))
if JOUEUR not in set(df["joueur"]):
    st.sidebar.info(f"Pas encore de replays de {JOUEUR} : upload tes parties sur ballchasing.com, "
                    "puis relance main.py et stats.py.")

profil_rangs, profil_moi, profil_pro = profil_des_rangs(rangs), profil_de(df, joueur), profil_de(pros, pro)
tableau = bilan(profil_rangs, profil_moi, profil_pro, pro)

# --- 1. Le verdict ---
col1, col2 = st.columns(2)
col1.metric("Niveau estimé", niveau_estime(tableau, profil_rangs))
col2.metric("Matchs analysés", int((df["joueur"] == joueur).sum()))

# --- 2. Les conseils ---
st.header("Tes 3 priorités")
for numero, p in enumerate(priorites(profil_rangs, profil_moi, profil_pro, pro), start=1):
    with st.container(border=True):
        st.subheader(f"{numero}. {p['stat']}")
        st.write(f"**{p['toi']:.1f}** → objectif **{p['objectif']:.1f}** (niveau {texte_brut(p['niveau'])}, "
                 f"il te manque {p['manque']:.0f} %)")
        st.write(f"👉 {p['conseil']}")
        st.write(f"🎓 Tuto : *{p['tuto']}*")

# --- 3. Le détail ---
st.header(f"Toi face aux rangs et à {texte_brut(pro)}")
fig = graphique(profil_rangs, profil_moi, profil_pro, joueur, pro)
st.pyplot(fig)
plt.close(fig)  # sinon chaque clic garde une figure de plus en mémoire
st.dataframe(tableau)  # la version tableau du graphique, pour lire les valeurs exactes
