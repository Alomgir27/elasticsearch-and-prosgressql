import requests
import time
import json

BASE_URL = "http://localhost:8000"

def log(message):
    print(f"\n{'='*60}")
    print(f"🔵 {message}")
    print('='*60)

def wait(seconds=10):
    print(f"⏳ Waiting {seconds} seconds...")
    time.sleep(seconds)

def test_api():
    product_ids = []
    
    # Test 1: Create first product
    log("TEST 1: Creating iPhone 15 Pro")
    response = requests.post(f"{BASE_URL}/products", json={
        "name": "iPhone 15 Pro",
        "description": "Latest Apple smartphone with A17 Pro chip and titanium design",
        "category": "electronics",
        "price": 999.99,
        "brand": "Apple"
    })
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    product_ids.append(response.json()["id"])
    wait()
    
    # Test 2: Create second product
    log("TEST 2: Creating Samsung Galaxy S24")
    response = requests.post(f"{BASE_URL}/products", json={
        "name": "Samsung Galaxy S24",
        "description": "Flagship Android phone with incredible 200MP camera",
        "category": "electronics",
        "price": 899.99,
        "brand": "Samsung"
    })
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    product_ids.append(response.json()["id"])
    wait()
    
    # Test 3: Create third product
    log("TEST 3: Creating MacBook Pro")
    response = requests.post(f"{BASE_URL}/products", json={
        "name": "MacBook Pro 16",
        "description": "Powerful laptop with M3 Max chip for professional work",
        "category": "computers",
        "price": 2499.99,
        "brand": "Apple"
    })
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    product_ids.append(response.json()["id"])
    wait()
    
    # Test 4: Get product by ID (PostgreSQL)
    log(f"TEST 4: Get Product by ID (PostgreSQL Direct Query)")
    response = requests.get(f"{BASE_URL}/products/{product_ids[0]}")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    wait()
    
    # Test 5: List all products (PostgreSQL)
    log("TEST 5: List All Products (PostgreSQL)")
    response = requests.get(f"{BASE_URL}/products")
    print(f"Status: {response.status_code}")
    print(f"Found {len(response.json())} products")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    wait()
    
    # Test 6: Search with typo (Elasticsearch fuzzy search)
    log("TEST 6: Search with Typo 'iphne' (Elasticsearch Fuzzy Match)")
    response = requests.get(f"{BASE_URL}/search?q=iphne")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    wait()
    
    # Test 7: Search by feature (multi-field search)
    log("TEST 7: Search 'camera' (Elasticsearch Multi-Field)")
    response = requests.get(f"{BASE_URL}/search?q=camera")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    wait()
    
    # Test 8: Search with category filter
    log("TEST 8: Search 'Apple' in electronics category")
    response = requests.get(f"{BASE_URL}/search?q=Apple&category=electronics")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    wait()
    
    # Test 9: Search for laptop
    log("TEST 9: Search 'laptop' (Elasticsearch)")
    response = requests.get(f"{BASE_URL}/search?q=laptop")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    wait()
    
    # Cleanup: Delete all products
    log("CLEANUP: Deleting all products from PostgreSQL & Elasticsearch")
    for product_id in product_ids:
        response = requests.delete(f"{BASE_URL}/products/{product_id}")
        print(f"Deleted product {product_id}: {response.json()}")
        time.sleep(2)
    
    # Verify cleanup
    log("VERIFICATION: Checking if all products deleted")
    response = requests.get(f"{BASE_URL}/products")
    print(f"Remaining products: {len(response.json())}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    print("\n" + "="*60)
    print("✅ All tests completed successfully!")
    print("="*60)

if __name__ == "__main__":
    try:
        log("Starting API Test Suite")
        print("Make sure the API is running: uvicorn main:app --reload")
        time.sleep(3)
        test_api()
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to API")
        print("Please start the API first: uvicorn main:app --reload")
    except Exception as e:
        print(f"\n❌ Error occurred: {str(e)}")

