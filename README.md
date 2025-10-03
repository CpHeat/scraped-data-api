# 📚 Book Scraper API

> **API REST read-only** exposant un catalogue intelligent de 1000 livres avec recherche sémantique et recommandations IA, alimentée par scraping automatisé.

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Try%20It-blue)](https://cpetit-bookscraperapi.kindglacier-2234e5a4.francecentral.azurecontainerapps.io/docs)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3.11+-blue)](https://www.python.org/)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue)](https://www.docker.com/)

![Swagger UI](screen.png)

## 🎯 Objectif du Projet

Projet de formation **Dev IA Simplon** (29/09 - 03/10/2025) démontrant :
- 🕷️ **Scraping avancé** avec Scrapy (livres de books.toscrape.com)
- 🤖 **Embeddings vectoriels** pour recherche sémantique (Azure OpenAI)
- 🚀 **API REST** moderne avec FastAPI et Clean Architecture
- ☁️ **Déploiement Azure** (Container Apps, PostgreSQL, Container Registry)

## 🏗️ Architecture Écosystème

```
┌─────────────────────────────────────────────────────────────────┐
│                     SCRAPING LAYER                              │
│  📦 Scrapy Spider (1x/heure)                                    │
│  └─ https://github.com/CpHeat/data-scraper                      │
│     ├─ Collecte 1000 livres                                     │
│     ├─ Génère embeddings (Azure OpenAI) si nouvelle description │
│     └─ Randomise prix/stock/ratings                             │
└──────────────────────┬──────────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                   STORAGE LAYER                             │
│  🗄️ Azure PostgreSQL Flexible Server + pgvector             │
│     ├─ books (1000 livres + embeddings)                     │
│     ├─ updates (snapshots historiques 1x/heure)             │
│     ├─ genres (taxonomie)                                   │
│     └─ IVFFLAT index (recherche vectorielle)                │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌───────────────────────────────────────────────────────────────────────────────────────────────────┐
│                      API LAYER (CE REPO)                                                          │
│  🚀 FastAPI + Clean Architecture                                                                  │
│     ├─ Recherche multi-critères (titre, genre, prix, etc.)                                        │
│     ├─ Moteur de recommandation IA (LangChain + GPT-4)                                            │
│     ├─ Tracking évolution prix/ratings                                                            │
│     └─ Read-only (pas de mutations)                                                               │
│                                                                                                   │
│  📦 Déployée sur Azure Container Apps                                                             │
│     └─ https://cpetit-bookscraperapi.kindglacier-2234e5a4.francecentral.azurecontainerapps.io/docs│
└───────────────────────────────────────────────────────────────────────────────────────────────────┘
```

## 🌟 Fonctionnalités

### 📖 Recherche & Filtrage
- **Recherche par titre** : Matching partiel sur 1000 livres
- **Filtrage multi-critères** : Genre, prix, rating, disponibilité
- **Pagination** : Navigation efficace dans le catalogue
- **Détails complets** : Description, UPC, stock, reviews, etc.

### 🤖 Intelligence Artificielle
- **Recommandations en langage naturel** : "Je veux un roman policier à moins de 25€ avec de bonnes critiques"
- **Recherche sémantique** : Matching par similarité d'embeddings (1536 dimensions)
- **Agent LangChain** : Orchestration GPT-4 pour interpréter les requêtes
- **Explications contextuelles** : Chaque recommandation inclut le raisonnement IA

### 📊 Monitoring & Évolution
- **Historique des prix** : Snapshots 2x/jour des variations (simulées par le scraper)
- **Évolution des ratings** : Suivi temporel des notes
- **Variations de stock** : Tracking de disponibilité

### 🏷️ Taxonomie
- **50+ genres** : Classification complète du catalogue

## 🚀 Démo en Ligne

**Swagger UI interactif** : [https://cpetit-bookscraperapi.kindglacier-2234e5a4.francecentral.azurecontainerapps.io/docs](https://cpetit-bookscraperapi.kindglacier-2234e5a4.francecentral.azurecontainerapps.io/docs)

### Exemples de Requêtes

**🤖 Recommandations IA (le plus impressionnant !)**
```bash
curl -X POST "https://cpetit-bookscraperapi.kindglacier-2234e5a4.francecentral.azurecontainerapps.io/book/recommend" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "I want a classic literature book under $30 with excellent reviews",
    "max_results": 5
  }'
```

**🔍 Recherche par titre**
```bash
curl "https://cpetit-bookscraperapi.kindglacier-2234e5a4.francecentral.azurecontainerapps.io/book/get_by_title?title=Shakespeare"
```

**📈 Évolution d'un livre**
```bash
curl "https://cpetit-bookscraperapi.kindglacier-2234e5a4.francecentral.azurecontainerapps.io/book/get_evolution?id=992&limit=10"
```

**💰 Filtrage par prix**
```bash
curl "https://cpetit-bookscraperapi.kindglacier-2234e5a4.francecentral.azurecontainerapps.io/book/get_by_price?price_min=10&price_max=25"
```

## 📋 Endpoints Disponibles

### 📚 Book

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| `GET` | `/book/all` | Liste paginée de tous les livres |
| `GET` | `/book/get_by_title?title=...` | Recherche par titre (matching partiel) |
| `GET` | `/book/get_by_genre?genre=...` | Filtrage par genre |
| `GET` | `/book/get_by_price?price_min=...&price_max=...` | Fourchette de prix |
| `GET` | `/book/get_by_rating?rating_min=...&rating_max=...` | Filtrage par note (0-5 étoiles) |
| `GET` | `/book/get_by_availability?available=true` | Livres en stock uniquement |
| `GET` | `/book/get_details?id=...` | Fiche détaillée d'un livre |
| `GET` | `/book/get_evolution?id=...&limit=10` | Historique prix/rating (snapshots 2x/jour) |
| `POST` | `/book/recommend` | Recommandations IA via LangChain + GPT-4 |

### 🏷️ Genre

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| `GET` | `/genre/all` | Liste exhaustive des genres disponibles |

### ⚙️ Système

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| `GET` | `/` | Informations API + index des endpoints |
| `GET` | `/health` | Health check (Docker + load balancers) |
| `GET` | `/docs` | Documentation Swagger UI |
| `GET` | `/openapi.json` | Spécification OpenAPI 3.1 |

## 🛠️ Stack Technique

### Backend
- **FastAPI** : Framework web async haute performance
- **Python 3.11** : Type hints, async/await natifs
- **Pydantic v2** : Validation de données
- **SQLAlchemy 2.0** : ORM async moderne
- **AsyncPG** : Driver PostgreSQL haute performance

### Intelligence Artificielle
- **Azure OpenAI** : GPT-4 (chat) + text-embedding-3-small (1536d)
- **LangChain** : Orchestration d'agent IA
- **pgvector** : Extension PostgreSQL pour recherche vectorielle
- **IVFFLAT Index** : Optimisation cosine similarity

### Infrastructure Azure
- **Azure Container Apps** : Hébergement serverless du conteneur
- **Azure Container Registry** : `cpetitcontainerregistry.azurecr.io`
- **Azure PostgreSQL Flexible Server** : Base de données managée
- **Resource Group** : `cpetitRG`

### DevOps
- **Docker** : Conteneurisation (Python 3.11-slim)
- **Docker Compose** : Orchestration locale
- **uvicorn** : Serveur ASGI haute performance

## 📊 Base de Données

### Schéma PostgreSQL + pgvector

```sql
-- Extension vectorielle
CREATE EXTENSION IF NOT EXISTS vector;

-- Livres (1000 entrées)
CREATE TABLE books (
    id SERIAL PRIMARY KEY,
    type VARCHAR(500),
    title VARCHAR(500),
    thumbnail VARCHAR(500),
    link VARCHAR(500),
    description TEXT,
    genre VARCHAR(100),
    upc VARCHAR(100) UNIQUE,
    rating INTEGER CHECK (rating BETWEEN 0 AND 5),
    price FLOAT,
    availability BOOLEAN,
    stock INTEGER,
    tax INTEGER,
    reviews INTEGER,
    scraped_at TIMESTAMPTZ,
    description_embedding vector(1536)  -- Embeddings Azure OpenAI
);

-- Index vectoriel (recherche sémantique)
CREATE INDEX books_description_embedding_idx
ON books USING ivfflat (description_embedding vector_cosine_ops)
WITH (lists = 100);

-- Historique temporel (snapshots 2x/jour)
CREATE TABLE updates (
    id SERIAL PRIMARY KEY,
    book_id INTEGER REFERENCES books(id),
    tax INTEGER,
    rating INTEGER,
    price FLOAT,
    stock INTEGER,
    reviews INTEGER,
    scraped_at TIMESTAMPTZ
);

-- Taxonomie (50+ genres)
CREATE TABLE genres (
    id SERIAL PRIMARY KEY,
    genre VARCHAR(100) UNIQUE
);
```

### Données
- **1000 livres** scrapés de [books.toscrape.com](https://books.toscrape.com)
- **Scraping automatisé** : 2 fois par jour via [data-scraper](https://github.com/CpHeat/data-scraper)
- **Données randomisées** : Prix (±5€), stock (+0/+5), reviews (+0/+5), rating (±1) pour simuler variations temporelles
- **Embeddings pré-calculés** : Générés côté scraper (optimisation performance)

## 🏃 Installation & Déploiement

### Prérequis
- Python 3.11+
- PostgreSQL avec extension `pgvector`
- Azure OpenAI (déploiements chat + embeddings)
- Docker (optionnel, recommandé)

### 1️⃣ Développement Local

```bash
# Clone
git clone <this-repo>
cd scraped-data-api

# Environnement virtuel
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Dépendances
pip install -r requirements.txt

# Configuration
cp .env.example .env
# Éditer .env avec vos credentials Azure

# Lancement
uvicorn app.main:app --reload
```

**API disponible sur** `http://localhost:8000` 🎉

### 2️⃣ Docker Local

```bash
# Build
docker build -t book-scraper-api .

# Run avec docker-compose (charge .env automatiquement)
docker-compose up --build

# Run manuel
docker run --env-file .env -p 8000:8000 book-scraper-api
```

## 📁 Architecture du Code

```
scraped-data-api/
├── app/
│   ├── main.py                        # Point d'entrée FastAPI
│   ├── config.py                      # Configuration (pydantic-settings)
│   │
│   ├── domain/                        # 🧠 COUCHE DOMAINE (Logique métier)
│   │   ├── entities/                  # Interfaces domaine (IBook, IGenre, etc.)
│   │   ├── ports/
│   │   │   ├── repositories/          # Contrats repository (IBookRepository)
│   │   │   └── services/              # Contrats services (IEmbeddingService)
│   │   └── usecases/                  # Cas d'usage (GetBookDetails, GetAIRecommendation, etc.)
│   │
│   ├── data/                          # 💾 COUCHE DATA (Persistance)
│   │   ├── connection.py              # Engine SQLAlchemy + pgvector
│   │   ├── models/                    # Modèles SQLAlchemy (Book, Genre, Update)
│   │   └── repositories/              # Implémentations repository (BookRepository)
│   │
│   ├── presentation/                  # 🌐 COUCHE PRESENTATION (API)
│   │   ├── routes/                    # Endpoints FastAPI (book.py, genre.py)
│   │   └── schemas/                   # Schémas Pydantic (requête/réponse)
│   │
│   ├── services/                      # 🔧 SERVICES EXTERNES
│   │   ├── embedding_service.py       # Azure OpenAI embeddings (non utilisé en prod, géré par scraper)
│   │   └── llm_agent_service.py       # Agent LangChain + GPT-4
│   │
│   └── dependencies/                  # 💉 Injection de dépendances
│       ├── database.py
│       ├── repositories.py
│       ├── services.py
│       └── usecases.py
│
├── Dockerfile                         # Image Python 3.11-slim
├── docker-compose.yml                 # Orchestration locale
├── requirements.txt                   # Dépendances Python
├── .env.example                       # Template configuration
├── .dockerignore
└── README.md
```

### 🏛️ Clean Architecture (Hexagonal)

Le projet suit les principes de **Clean Architecture** pour garantir :

#### 1. **Domain Layer** (Cœur métier)
- ✅ Indépendant de frameworks/DB/API
- ✅ Interfaces pures (IBook, IBookRepository)
- ✅ Logique métier dans les **Use Cases**

#### 2. **Data Layer** (Adaptateurs DB)
- ✅ Implémente les contrats du domaine
- ✅ SQLAlchemy + AsyncPG
- ✅ Isolation de la persistance

#### 3. **Presentation Layer** (Adaptateurs API)
- ✅ FastAPI routes + Pydantic schemas
- ✅ Conversion domaine ↔ API
- ✅ Gestion HTTP/validation

#### 4. **Services Layer** (Adaptateurs externes)
- ✅ Azure OpenAI
- ✅ LangChain agent
- ✅ Isolation des dépendances externes

**Avantages** :
- 🧪 **Testabilité** : Mock facile des dépendances
- 🔄 **Maintenabilité** : Changement de DB/framework sans impact métier
- 📦 **Scalabilité** : Ajout de features isolé

## 🔧 Configuration

### Variables d'Environnement

Créer un fichier `.env` à la racine :

```env
# ─────────────────────────────────────────────────────────
# API
# ─────────────────────────────────────────────────────────
API_TITLE=Data Scraping API
API_VERSION=0.9.1
DEBUG=true
SQL_DEBUG=false
HOST=0.0.0.0
PORT=8000

# ─────────────────────────────────────────────────────────
# Azure PostgreSQL
# ─────────────────────────────────────────────────────────
DB_HOST=your-server.postgres.database.azure.com
DB_PORT=5432
DB_NAME=your-database
DB_USERNAME=your-user
DB_PASSWORD=your-password
DB_SSL_MODE=require   # Obligatoire pour Azure

# ─────────────────────────────────────────────────────────
# Azure OpenAI (requis pour /book/recommend uniquement)
# ─────────────────────────────────────────────────────────
AZURE_OPENAI_API_KEY=your-api-key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_CHAT_API_VERSION=2024-02-15-preview
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4-deployment-name
AZURE_OPENAI_EMBEDDING_API_VERSION=2024-02-15-preview
AZURE_OPENAI_EMBEDDING_DEPLOYMENT=text-embedding-3-small
```

**Notes** :
- Les embeddings sont **pré-calculés** par le scraper → `AZURE_OPENAI_EMBEDDING_*` utilisé uniquement côté scraping
- L'endpoint `/book/recommend` nécessite `AZURE_OPENAI_CHAT_*`

## 🤖 Fonctionnement de l'IA

### 1. Génération des Embeddings (Scraper)
```python
# Côté scraper (https://github.com/CpHeat/data-scraper)
description_embedding = azure_openai.embeddings.create(
    model="text-embedding-3-small",
    input=book_description
).data[0].embedding  # vector(1536)

# Stocké dans PostgreSQL
INSERT INTO books (..., description_embedding)
VALUES (..., '[0.123, -0.456, ...]'::vector(1536));
```

### 2. Recherche Sémantique (API)
```python
# Recherche par similarité cosine dans PostgreSQL
SELECT id, title, description,
       1 - (description_embedding <=> query_embedding) AS similarity
FROM books
ORDER BY description_embedding <=> query_embedding
LIMIT 10;
```

### 3. Agent LangChain (API)
```python
# L'agent reçoit :
# - La requête utilisateur : "classic literature under $30"
# - Les livres les plus similaires sémantiquement (3x plus que demandés par l'utilisateur)
# GPT-4 filtre/classe/explique les recommandations

agent.run(
    query=user_query,
    books=semantic_search_results
)
```

**Workflow complet** :
1. 🕷️ **Scraper** → Génère embeddings → Stocke dans PostgreSQL
2. 🔍 **API** → Recherche vectorielle → 10 candidats
3. 🤖 **GPT-4** → Filtre + explications → Réponse utilisateur

## 🐛 Troubleshooting

### Logs SQL envahissants
```env
SQL_DEBUG=false
```

### Erreur "Database URL not configured"
Vérifier `.env` :
```env
DB_HOST=...
DB_USERNAME=...
DB_PASSWORD=...
DB_NAME=...
```

## 📚 Ressources

### Ce Projet
- **API Live** : [https://cpetit-bookscraperapi.kindglacier-2234e5a4.francecentral.azurecontainerapps.io/docs](https://cpetit-bookscraperapi.kindglacier-2234e5a4.francecentral.azurecontainerapps.io/docs)
- **Scraper Scrapy** : [https://github.com/CpHeat/data-scraper](https://github.com/CpHeat/data-scraper)

### Technologies
- **FastAPI** : [fastapi.tiangolo.com](https://fastapi.tiangolo.com/)
- **pgvector** : [github.com/pgvector/pgvector](https://github.com/pgvector/pgvector)
- **LangChain** : [python.langchain.com](https://python.langchain.com/)
- **Azure OpenAI** : [learn.microsoft.com/azure/ai-services/openai](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- **Azure Container Apps** : [learn.microsoft.com/azure/container-apps](https://learn.microsoft.com/en-us/azure/container-apps/)

### Sources de Données
- [books.toscrape.com](https://books.toscrape.com) - Catalogue de 1000 livres

## 📝 Licence

**Projet académique** - Formation Dev IA Simplon
MIT License

## 👤 Auteur

**Charles Petit**
Projet solo - Semaine du 29 septembre au 3 octobre 2025
Formation Développeur IA - Simplon

---

<div align="center">

**Stack** : FastAPI • Python 3.11 • PostgreSQL • pgvector • Azure OpenAI • LangChain
**Infra** : Azure Container Apps • Azure Container Registry • Docker

⭐ **Portfolio** : Démonstration de compétences scraping, API REST, IA générative et DevOps Azure

</div>