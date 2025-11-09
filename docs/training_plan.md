# Plan de Formation Proposé

## Module 1 – Fondamentaux REST (0.5 jour)
- Concepts : ressources, représentations, stateless, verbes HTTP, HATEOAS.
- Exercices : cartographier les ressources du domaine produits/commandes.

## Module 2 – Atelier FastAPI (1 jour)
- Installation environnement + virtualenv.
- Création d'une première route, schémas Pydantic, validation.
- Gestion des erreurs personnalisées (`HTTPException`).
- Ajout de la persistance SQLite/SQLAlchemy.

## Module 3 – Sécurité & Authentification (0.5 jour)
- Hashage des mots de passe, introduction JWT.
- Mise en œuvre OAuth2 password flow avec FastAPI.
- Manipulation des dépendances (`Depends`).

## Module 4 – Tests & Client Python (0.5 jour)
- Tests unitaires & d'intégration avec `pytest` + `TestClient`.
- Implémentation du client `requests`, gestion des erreurs réseau.

## Module 5 – Docker & Déploiement (1 jour)
- Construction d'image, best practices (multi-stage, secrets).
- Déploiement sur un PaaS (Heroku/AWS) et configuration.
- Publication RapidAPI, tarification, monitoring.

## Module 6 – Atelier pratique (0.5 jour)
- Mise en situation : ajout d'une ressource supplémentaire (ex: catégories).
- Extension du client + tests.
- Rétrospective et questions/réponses.
