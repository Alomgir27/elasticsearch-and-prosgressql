from elasticsearch import Elasticsearch

ES_HOST = "http://localhost:9200"
ES_INDEX = "products"

es = Elasticsearch([ES_HOST], headers={"accept": "application/json", "content-type": "application/json"})

def init_elasticsearch():
    try:
        es.indices.get(index=ES_INDEX)
    except:
        es.indices.create(
            index=ES_INDEX,
            mappings={
                "properties": {
                    "id": {"type": "integer"},
                    "name": {"type": "text"},
                    "description": {"type": "text"},
                    "category": {"type": "keyword"},
                    "price": {"type": "float"},
                    "brand": {"type": "keyword"}
                }
            }
        )

def index_product(product_data):
    es.index(index=ES_INDEX, id=product_data["id"], document=product_data)

def search_products(query, category=None):
    must_queries = [
        {"multi_match": {
            "query": query,
            "fields": ["name^2", "description", "brand"],
            "fuzziness": "AUTO"
        }}
    ]
    
    if category:
        must_queries.append({"term": {"category": category}})
    
    results = es.search(
        index=ES_INDEX,
        query={
            "bool": {
                "must": must_queries
            }
        }
    )
    return [hit["_source"] for hit in results["hits"]["hits"]]

def delete_product_from_es(product_id):
    es.delete(index=ES_INDEX, id=product_id, ignore=[404])

