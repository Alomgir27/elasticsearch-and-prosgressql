# Product Search API - Learn PostgreSQL & Elasticsearch

A simple project to learn **PostgreSQL** (structured data storage) and **Elasticsearch** (full-text search).

## 🎯 What You'll Learn

### PostgreSQL
- Creating tables with SQLAlchemy ORM
- CRUD operations (Create, Read, Update, Delete)
- Primary keys, indexes, and data types
- Database relationships and constraints

### Elasticsearch
- Document indexing
- Full-text search with relevance scoring
- Fuzzy matching for typo tolerance
- Filtering and multi-field queries
- Field boosting (name^2 = prioritize name matches)

## 🚀 Setup & Run

### 1. Start PostgreSQL & Elasticsearch
```bash
docker-compose up -d
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the API
```bash
uvicorn main:app --reload
```

API will be available at: `http://localhost:8000`  
Docs (Swagger UI): `http://localhost:8000/docs`

## 📚 Try It Out

### Create Products
```bash
curl -X POST "http://localhost:8000/products" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "iPhone 15 Pro",
    "description": "Latest Apple smartphone with A17 chip",
    "category": "electronics",
    "price": 999.99,
    "brand": "Apple"
  }'

curl -X POST "http://localhost:8000/products" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Samsung Galaxy S24",
    "description": "Flagship Android phone with amazing camera",
    "category": "electronics",
    "price": 899.99,
    "brand": "Samsung"
  }'
```

### Search with Elasticsearch (Fuzzy & Smart)
```bash
# Typo tolerance: "iphne" finds "iPhone"
curl "http://localhost:8000/search?q=iphne"

# Multi-field search: searches name, description, brand
curl "http://localhost:8000/search?q=camera"

# Filter by category
curl "http://localhost:8000/search?q=phone&category=electronics"
```

### PostgreSQL Direct Queries
```bash
# Get by ID (PostgreSQL)
curl "http://localhost:8000/products/1"

# List all (PostgreSQL)
curl "http://localhost:8000/products"

# Delete (removes from both PostgreSQL & Elasticsearch)
curl -X DELETE "http://localhost:8000/products/1"
```

## 🔍 Key Differences

| Feature | PostgreSQL | Elasticsearch |
|---------|-----------|---------------|
| **Use Case** | Structured data storage | Full-text search |
| **Query Type** | Exact matches, SQL queries | Fuzzy, relevance-based search |
| **Strength** | Data integrity, transactions | Search speed, typo tolerance |
| **Example** | Get product by ID | Search "laptop" finds "Laptop", "laptops", "lptop" |

## 🛠️ Explore Further

1. **PostgreSQL**: Connect with any SQL client to `localhost:5432`
2. **Elasticsearch**: View indices at `http://localhost:9200/_cat/indices`
3. **Modify mappings** in `search.py` to change search behavior
4. **Add more fields** in `models.py` to practice schema design

## 🧹 Cleanup
```bash
docker-compose down -v
```

