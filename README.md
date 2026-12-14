# miniChat – RAG & chunking

Trois mini-projets indépendants (FastAPI + Next.js) :

| Commande | Projet | Clé Google ? |
|---|---|---|
| `python run.py minichat`  | Chat streaming avec Gemini (prompt système éditable) | oui |
| `python run.py search`    | Comparaison BM25 / embeddings Gemini / fusion RRF en SSE | oui |
| `python run.py semantic`  | Découpage sémantique (all-MiniLM-L6-v2) avec graphe des distances | non |

## Prérequis
- Python 3.10+ et Node.js 20+
- Pour `minichat` et `search` : une clé gratuite https://aistudio.google.com/apikey
- Pour `semantic` : internet à la 1re exécution (téléchargement du modèle ~90 Mo depuis HuggingFace)

## Lancer
```bash
python run.py minichat      # ou search / semantic
```
Au premier lancement, le script crée le venv, installe les dépendances (pip + npm), démarre
le backend (http://127.0.0.1:8000) et le frontend (http://localhost:3000) et ouvre le navigateur.
`Ctrl+C` arrête tout.

Pour `minichat` / `search` : le script crée `backend/.env` depuis `.env.example` et s'arrête.
Édite-le, remplace `colle_ta_cle_ici` par ta clé, relance.
(`semantic_chunking` n'a besoin d'aucune clé.)

## Lancer à la main (2 terminaux), exemple pour `search_v0`
```bash
# terminal 1
cd search_v0/backend
python -m venv .venv && source .venv/bin/activate      # Windows : .venv\Scripts\activate
pip install -r requirements.txt
python main.py                                          # http://127.0.0.1:8000

# terminal 2
cd search_v0/frontend
npm install && npm run dev                              # http://localhost:3000
```
`semantic_chunking/backend/main_1.py` est un script autonome (Parent/Child chunking) : `python main_1.py`.

## Dépannage
- **« Impossible de joindre le backend »** : le backend n'est pas lancé sur le port 8000.
- **Erreur « API key required »** : `GOOGLE_API_KEY` absente/invalide dans `backend/.env`.
- **Erreur de modèle Gemini (404)** : change le modèle via `GEMINI_MODEL=...` dans `minichat_v0/backend/.env`.
- Ports 8000/3000 occupés : arrête l'autre projet (un seul à la fois).
