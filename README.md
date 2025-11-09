# Service API REST "Product Orders"

Projet pédagogique complet couvrant la conception, le développement, les tests et le déploiement Docker/RapidAPI d'un service RESTful écrit en Python avec FastAPI.

## Objectifs couverts
- Compréhension des principes REST (ressources, stateless, méthodes HTTP, gestion des erreurs).
- Implémentation d'un service FastAPI sécurisé avec JWT et persistance SQLAlchemy.
- Client Python `requests` pour consommer l'API.
- Tests automatisés via `pytest` et `fastapi.testclient`.
- Containerisation avec Docker et guide de publication sur RapidAPI.

## Structure du projet
```
app/
  config.py         # Paramètres applicatifs
  database.py       # Session SQLAlchemy et Base
  models.py         # Modèles ORM (User, Product, Order, OrderItem)
  schemas.py        # Schémas Pydantic d'I/O
  security.py       # Hashage et JWT
  crud.py           # Opérations de persistance
  dependencies.py   # Dépendances FastAPI (auth)
  routers/          # Routes auth, users, products, orders
  main.py           # Entrée FastAPI
client/
  client.py         # Client REST Python
tests/
  conftest.py       # Fixtures FastAPI + DB mémoire
  test_api.py       # Tests end-to-end
Dockerfile          # Image de production
requirements.txt    # Dépendances Python
README.md           # Guide principal
docs/api_contract.md          # Contrat OpenAPI résumé
docs/deployment_rapidapi.md   # Guide RapidAPI
```

## Pré-requis
- Python 3.11+
- SQLite (embarqué)
- (Optionnel) Docker Desktop

## Mise en route locale
```bash
python -m venv .venv
.venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload
```
L'API est accessible sur `http://127.0.0.1:8000`. La documentation interactive SwaggerUI se trouve sur `http://127.0.0.1:8000/docs`.

## Ressources principales
| Ressource | URI | Méthodes clés | Authentification |
|-----------|-----|---------------|------------------|
| Authentification | `/auth/register`, `/auth/login` | POST | Non (register), Non (login) |
| Utilisateurs | `/users/me`, `/users/` | GET | JWT obligatoire |
| Produits | `/products/`, `/products/{id}` | GET, POST, PUT, DELETE | JWT obligatoire |
| Commandes | `/orders/`, `/orders/{id}` | GET, POST | JWT obligatoire |

Tous les détails (corps JSON, statuts) figurent dans `docs/api_contract.md`.

## Sécurité
- Hashage des mots de passe via `passlib[bcrypt]`.
- Tokens d'accès JWT (`HS256`) générés à partir du secret dans `app/config.py` (surchargable via `.env`).
- Dépendance `get_current_user` impose un header `Authorization: Bearer <token>` pour les routes protégées.

## Client Python
Un client minimaliste est fourni dans `client/client.py` :
```bash
python client/client.py
```
Il enregistre un utilisateur, réalise un login, crée un produit puis une commande.

## Tests automatisés
```bash
pytest
```
Les tests montent une base SQLite en mémoire et couvrent le flux complet (register → login → CRUD produit → création commande).

## Containerisation
```bash
docker build -t product-orders-api .
docker run -p 8000:8000 product-orders-api
```

## Publication RapidAPI
Le guide détaillé est disponible dans `docs/deployment_rapidapi.md` : étapes de préparation Docker, exposition sur un fournisseur (Heroku/AWS) puis publication RapidAPI (plans, quotas, clés).

## Plan de formation recommandé
1. Lecture de `docs/api_contract.md` pour comprendre les ressources.
2. Lancement local de l'API et expérimentation via SwaggerUI.
3. Étude et adaptation du client Python.
4. Containerisation avec Dockerfile fourni.
5. Suivi du guide RapidAPI pour publication.

## Variables d'environnement utiles
```
DATABASE_URL=sqlite:///./app.db
SECRET_KEY=change-me
ACCESS_TOKEN_EXPIRE_MINUTES=60
```
Créer un fichier `.env` à la racine pour les surcharger.

---
Pour toute extension (PostgreSQL/MySQL, monitoring, CI/CD), se référer aux sections "Prochaines étapes" des documents dans `docs/`.
