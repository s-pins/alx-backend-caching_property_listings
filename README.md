# ALX Backend Caching Property Listings

This project implements a Django-based property listing application with Redis caching at multiple levels. It demonstrates various caching strategies including view-level caching, low-level queryset caching, and proper cache invalidation techniques. The application uses Docker to containerize PostgreSQL for data persistence and Redis for caching.

## Table of Contents
- [Features](#features)
- [Setup](#setup)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Docker Services](#docker-services)
  - [Database Migrations](#database-migrations)
  - [Running the Django Application](#running-the-django-application)
- [Usage](#usage)
  - [Testing View-Level Caching](#testing-view-level-caching)
  - [Testing Low-Level Caching and Invalidation](#testing-low-level-caching-and-invalidation)
  - [Retrieving Cache Metrics](#retrieving-cache-metrics)

## Features
- **View-Level Caching**: Caches the entire response of the property list view.
- **Low-Level Queryset Caching**: Caches `Property` querysets directly in Redis.
- **Cache Invalidation**: Automatically invalidates relevant caches using Django signals on `Property` create, update, or delete.
- **Dockerized Services**: PostgreSQL and Redis are managed via `docker-compose`.
- **Cache Metrics Analysis**: Functionality to retrieve and log Redis cache hit/miss statistics.

## Setup

### Prerequisites
- Python 3.x
- Docker and Docker Compose
- `pip` (Python package installer)

### Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd alx-backend-caching_property_listings
    ```
2.  **Create and activate a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
3.  **Install Python dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    (Note: A `requirements.txt` file will be generated if not present.)

### Docker Services

Start the PostgreSQL and Redis containers using Docker Compose:
```bash
docker compose up -d
```
This will start `postgres` on `localhost:5434` and `redis` on `localhost:6380`.

### Database Migrations

Apply Django database migrations to create the schema:
```bash
source venv/bin/activate
python manage.py migrate
```

### Running the Django Application

Start the Django development server:
```bash
source venv/bin/activate
python manage.py runserver
```
The application will be accessible at `http://127.0.0.1:8000/`.

## Usage

### Testing View-Level Caching

1.  Open your browser or a tool like `curl` to access the property list endpoint:
    ```bash
    curl -I http://127.0.0.1:8000/api/properties/
    ```
    The first request will hit the database. Subsequent requests within 15 minutes should be served from the cache.
2.  You should observe a `Cache-Control: max-age=900` header in the response, indicating caching.

### Testing Low-Level Caching and Invalidation

1.  **Create a superuser** to access the Django admin:
    ```bash
    source venv/bin/activate
    python manage.py createsuperuser
    ```
    Follow the prompts to create your superuser.
2.  **Access Django Admin:** Go to `http://127.0.0.1:8000/admin/` and log in with your superuser credentials.
3.  **Add a Property:** Navigate to the "Properties" section and add a new property.
4.  **Observe Cache Invalidation:** In your Django development server console, you should see messages like "Cache invalidated due to Property save." or "Cache invalidated due to Property delete."
5.  **Verify `get_all_properties()` behavior:**
    *   Restart your Django server (or clear the cache manually).
    *   The first call to `get_all_properties()` will fetch from the DB and populate the cache.
    *   Subsequent calls will retrieve from Redis.
    *   Modifying or deleting a property via the admin will invalidate this cache, causing the next call to `get_all_properties()` to hit the database again.

### Retrieving Cache Metrics

You can retrieve Redis cache metrics by executing a Django shell command:
```bash
source venv/bin/activate
python manage.py shell
```
Then, within the shell:
```python
from properties.utils import get_redis_cache_metrics
metrics = get_redis_cache_metrics()
print(metrics)
```
This will display the `keyspace_hits`, `keyspace_misses`, total requests, and hit ratio.
The metrics are also logged to the console when `get_redis_cache_metrics()` is called.
