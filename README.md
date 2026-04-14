# GreenBet ♠ — Le casino le plus Green

Projet pédagogique EFREI Paris — Numérique Durable TI616.
Casino fictif éco-conçu : zéro argent réel, zéro framework lourd, zéro tracker.

## Lancer le projet en local

```bash
# 1. Dépendances Python
pip install -r requirements.txt

# 2a. SQLite (développement local — automatique au 1er lancement)
python app.py

# 2b. MySQL (optionnel, production)
mysql -u root -p < database/schema.sql
# puis configurer les variables d'environnement DB_ENGINE=mysql, MYSQL_*
python app.py
```

Le serveur démarre sur `http://127.0.0.1:5000`.

## Compte admin par défaut

| Email | Mot de passe |
|-------|-------------|
| `admin@greenbet.fr` | `admin1234` |

> **Note** : le hash bcrypt de `admin1234` est pré-inséré dans le schéma SQL.
> Pour SQLite, le compte est créé automatiquement via `init_sqlite()`.

## Structure

```
GreenBet/
├── app.py               # Entrée Flask
├── config.py            # Config DB / sessions
├── requirements.txt
├── database/
│   ├── db.py            # Helper connexion SQLite/MySQL
│   └── schema.sql
├── models/              # Couche accès données
├── controllers/         # Blueprints Flask (MVC)
├── templates/           # Jinja2 HTML
└── static/              # CSS + JS vanilla
```

## Jeux disponibles

| Jeu | Description |
|-----|-------------|
| ♠ Blackjack | JS vanilla, 52 cartes, Fisher-Yates, résultat sauvé côté serveur |
| ⚫ Roulette verte | Résultat généré **côté serveur** uniquement (anti-triche) |
| ♦ Poker simplifié | À venir |

## Engagements Green IT

→ Voir `GREEN.md`

## Déploiement

Compatible **PythonAnywhere** et **Render** (voir `.env.example` si disponible).
