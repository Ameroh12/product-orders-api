# Déploiement & Publication RapidAPI

Ce guide décrit la mise en production de l'API FastAPI via Docker, l'hébergement (Heroku/AWS) et la publication finale sur RapidAPI.

## 1. Préparation de l'image Docker
1. Vérifier le fichier `Dockerfile`.
2. Construire l'image localement :
   ```bash
   docker build -t product-orders-api .
   ```
3. Tester en local :
   ```bash
   docker run -p 8000:8000 product-orders-api
   ```
   SwaggerUI : http://127.0.0.1:8000/docs.

## 2. Choix de l'hébergeur
- **Heroku** (via container registry) : simple, plan gratuit limité.
- **AWS (ECS/Fargate)** : escalabilité, coûts à surveiller.
- **Railway, Render, Fly.io** : alternatives rapides.

### Exemple Heroku
```bash
heroku login
heroku container:login
heroku create product-orders-api-demo
heroku container:push web -a product-orders-api-demo
heroku container:release web -a product-orders-api-demo
heroku open -a product-orders-api-demo
```
Configurer `DATABASE_URL` & `SECRET_KEY` via `heroku config:set` si besoin.

## 3. Tests de pré-production
- Vérifier l'accès HTTPS public.
- Tester les endpoints critiques : `/auth/register`, `/auth/login`, `/products/`, `/orders/`.
- Contrôler les headers CORS (`FastAPI` gère si configuré, sinon ajouter `fastapi.middleware.cors` avant déploiement public).

## 4. Publication RapidAPI
1. Créer un compte sur https://rapidapi.com.
2. "Add New API" ➜ Renseigner nom, description, catégorie.
3. Onglet **Settings** :
   - Endpoint type : "REST"
   - Base URL : URL publique (ex. `https://product-orders-api-demo.herokuapp.com`)
   - Auth method : `Header` + `Authorization`
   - Header sample : `Authorization: Bearer <token>`
4. Onglet **Endpoints** :
   - Importer via "Add by Upload" la documentation OpenAPI (FastAPI génère `http(s)://<host>/openapi.json`).
   - Vérifier et compléter descriptions, paramètres, exemples.
5. Onglet **Pricing** : définir les quotas (gratuit, freemium, payant) selon le projet.
6. Onglet **Security** : activer la limitation de débit (ex. 60 req/min) et le logging.
7. Onglet **Testing** : utiliser l'interface intégrée pour exécuter `POST /auth/login` puis une route protégée avec le token.
8. "Publish" ➜ choix `Private`, `Public` ou `Enterprise`.

## 5. Gestion des clés & monitoring
- RapidAPI génère une clé client (`X-RapidAPI-Key`). Documenter son usage dans README.
- Configurer un webhook ou exporter les logs pour surveillance.
- Mettre en place un plan de rotation de la clé serveur (`SECRET_KEY`).

## 6. Bonnes pratiques supplémentaires
- Ajouter CORS via `fastapi.middleware.cors.CORSMiddleware` avant mise en prod.
- Utiliser une base managée (PostgreSQL) pour production : adapter `DATABASE_URL`.
- Activer HTTPS forcé sur l'hébergeur.
- Intégrer un pipeline CI/CD (GitHub Actions) pour tester avant déploiement.

## 7. Checklist de validation
- [ ] Image Docker construite et poussée sur registre.
- [ ] Variables d'environnement sécurisées.
- [ ] Tests d'intégration passés.
- [ ] Documentation RapidAPI complète (exemples, erreurs, tarifs).
- [ ] Monitoring activé (RapidAPI Analytics + hébergeur).
