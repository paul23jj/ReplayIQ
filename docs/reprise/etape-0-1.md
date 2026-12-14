# Fiche de reprise : étapes 0 et 1 (14/12/2026)

## Où on en est
- ✅ Étape 0 : installation (Python, PyCharm, Git, clé API ballchasing dans `.env`)
- ✅ Étape 1 : `main.py` télécharge des replays depuis l'API ballchasing → `data/raw/*.json`
- ⏭️ Prochaine étape : **étape 2**, lire ces JSON avec pandas et calculer des stats

## Ce que fait `main.py`, en 4 temps
1. **Lit la clé** dans `.env` avec `load_dotenv()`, puis `os.getenv(...)`
2. **Ping** l'API (`GET /api/`) pour vérifier la clé : la réponse donne ton pseudo
3. **Cherche** tes replays (`uploader=me`). S'il n'y en a pas, il prend 10 replays de pros en 3v3 classé
4. **Télécharge** le détail de chaque replay en JSON, en sautant ceux déjà présents

## Les notions à retenir
| Notion | En une phrase |
|---|---|
| API REST | Une URL qu'on appelle et qui répond avec des données (ici en JSON) |
| `requests.get(url)` | Fait l'appel ; `.json()` transforme la réponse en dictionnaire Python |
| En-tête `Authorization` | Là où on met la clé pour prouver qui on est |
| Code `401` / `429` | 401 = clé refusée ; 429 = trop d'appels trop vite (d'où le `time.sleep`) |
| `.env` + `.gitignore` | La clé reste sur ton PC et ne part jamais sur GitHub |
| `Path("data/raw")` | Manipuler des chemins de fichiers proprement |

## Pour relancer
```
python main.py
```
(ou le bouton ▶ dans PyCharm, sur `main.py`)

## À faire de ton côté
- **Avoir TES replays** : dans Rocket League, en fin de match, clique sur « Sauvegarder le replay ».
  Ensuite, upload-les sur https://ballchasing.com/upload, ou installe BakkesMod avec le plugin
  d'upload automatique vers ballchasing.
  Dès que tu as des replays en ligne, `main.py` prend les tiens automatiquement.

## Pour tester si tu as retenu (sans regarder le code)
1. Pourquoi la clé est dans `.env` et pas dans `main.py` ?
2. Que veut dire une réponse `401` ?
3. Pourquoi relancer le script ne retélécharge pas tout ?
