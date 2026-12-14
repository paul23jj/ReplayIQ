# Fiche de reprise : étape 6, l'app web avec Streamlit (14/12/2026)

## Où on en est
- ✅ Étape 6 : `app.py` affiche tout dans le navigateur : niveau estimé, 3 priorités avec conseils, graphique, tableau
- 🏁 **Les 6 étapes de la feuille de route sont faites.** Suites possibles plus bas.

## Lancer l'app
```
streamlit run app.py
```
Le navigateur s'ouvre sur http://localhost:8501. Pour arrêter : `Ctrl+C` dans le terminal.
Dans la barre de gauche, tu choisis **le joueur** et **le pro** dont tu veux le style.

## Ce qui a changé
- **`comparaison.py` et `conseils.py` sont rangés en fonctions** (`charger`, `profil_des_rangs`, `profil_de`, `bilan`,
  `graphique`, `priorites`). Le code « à lancer » est sous `if __name__ == "__main__":`.
  Résultat : `python comparaison.py` marche toujours, et `app.py` peut **importer** les fonctions sans rien lancer.
- **`app.py`** (nouveau) assemble ces fonctions dans une page Streamlit.

## Les notions à retenir
| Code | Ce que ça fait |
|---|---|
| `def nom(param): ... return x` | Une fonction : du code réutilisable, qu'on appelle quand on veut |
| `if __name__ == "__main__":` | « Seulement si on lance CE fichier », pas quand un autre l'importe |
| `st.title`, `st.write`, `st.header` | Écrire du texte sur la page |
| `st.sidebar.selectbox("…", options)` | Une liste déroulante dans la barre de gauche |
| `st.metric("Niveau", "Or")` | Un gros chiffre mis en avant |
| `st.pyplot(fig)` / `st.dataframe(df)` | Afficher un graphique matplotlib / un tableau pandas |
| `@st.cache_data` | Ne pas relire le CSV à chaque clic |

**Le principe de Streamlit** : à chaque clic, tout le fichier est relancé de haut en bas avec les nouvelles valeurs.

## Tests faits
- L'app tourne sans erreur. Quand on change de joueur, tout se met à jour (testé avec `streamlit.testing`).
- Un joueur du groupe Or est estimé **Or**, un joueur du groupe Grand Champion est estimé **Grand Champion** ✅

## Suites possibles (à choisir ensemble)
1. **Tes replays** : toujours la priorité n°1. Sans eux, l'app analyse des joueurs de démo.
2. **Mise en ligne** sur Streamlit Community Cloud (gratuit) : un lien à mettre sur LinkedIn et dans ton CV.
   Il faudra que l'app trouve des données en ligne (aujourd'hui `data/` reste sur ton PC).
3. **Plus de données** : 10 replays par rang, c'est peu. 50 ou plus rendraient les moyennes fiables.
4. **Plus de stats** : rotations, démos, prise de décision.
5. **Bibliothèque de tutos** : relier chaque « 🎓 Tuto » à une vraie vidéo ou un training pack.

## Pour tester si tu as retenu
1. À quoi sert `if __name__ == "__main__":`, et pourquoi on en avait besoin pour l'app ?
2. Que se passe-t-il dans Streamlit quand tu changes le joueur dans la liste ?
3. Quelle commande lance l'app ?
