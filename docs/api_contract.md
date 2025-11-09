# Contrat API REST

## En-têtes communs
- `Content-Type: application/json`
- `Authorization: Bearer <token>` pour les routes protégées

## Authentification
### POST /auth/register
- Corps :
```json
{
  "full_name": "Alice Doe",
  "email": "alice@example.com",
  "password": "MotDePasse123"
}
```
- Réponses : `201` avec l'utilisateur créé, `400` si l'email existe déjà.

### POST /auth/login
- Corps (form-data `application/x-www-form-urlencoded`) :
```
username=alice@example.com
password=MotDePasse123
```
- Réponse : `200` + token JWT `{ "access_token": "...", "token_type": "bearer" }`
- Erreur : `401` si les identifiants sont invalides.

## Utilisateurs
### GET /users/me
- Auth requis
- Réponse `200` :
```json
{
  "id": 1,
  "full_name": "Alice Doe",
  "email": "alice@example.com",
  "is_active": true,
  "created_at": "2025-11-08T10:15:30Z"
}
```

### GET /users/
- Paramètres query : `skip` (default 0), `limit` (default 100)
- Réponse `200` : liste des utilisateurs.

## Produits
### POST /products/
- Auth requis
- Corps :
```json
{
  "name": "Laptop",
  "description": "15\" workstation",
  "price": 1999.99,
  "stock": 5
}
```
- Réponse `201` : produit créé.
- Erreurs : `422` validation, `401` token manquant.

### GET /products/
- Query : `skip`, `limit`
- Réponse `200` : liste paginée.

### GET /products/{id}
- Réponse `200` avec produit, `404` si inexistant.

### PUT /products/{id}
- Corps partiel possible:
```json
{
  "price": 1799.99,
  "stock": 3
}
```
- Réponse `200`, `404` si inexistant.

### DELETE /products/{id}
- Réponse `204`, `404` si inexistant.

## Commandes
### POST /orders/
- Corps :
```json
{
  "items": [
    { "product_id": 1, "quantity": 2 },
    { "product_id": 3, "quantity": 1 }
  ]
}
```
- Réponse `201` :
```json
{
  "id": 1,
  "user_id": 1,
  "total_amount": 3799.97,
  "created_at": "2025-11-08T10:20:00Z",
  "items": [
    { "id": 1, "product_id": 1, "quantity": 2, "unit_price": 1499.99 },
    { "id": 2, "product_id": 3, "quantity": 1, "unit_price": 799.99 }
  ]
}
```
- Erreurs : `400` (stock insuffisant ou produit introuvable), `401` (auth), `422` (validation).

### GET /orders/
- Liste paginée des commandes de l'utilisateur connecté.

### GET /orders/{id}
- Détails d'une commande appartenant à l'utilisateur. `404` si non trouvée ou appartenant à un autre utilisateur.

## Codes d'erreurs supplémentaires
- `401 Unauthorized` : token manquant ou invalide.
- `403 Forbidden` : réservé à des futures règles métiers.
- `404 Not Found` : ressource inexistante.
- `422 Unprocessable Entity` : validation Pydantic.
- `500 Internal Server Error` : inattendu (journalisé côté serveur).
