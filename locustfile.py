"""
Locust Load Test for Qdrant Vector Database
============================================
Run with: locust -f locustfile.py --host=http://localhost:6333
Then open: http://localhost:8089 in your browser
"""

from locust import HttpUser, task, between
import random


class QdrantUser(HttpUser):
    """Simulates a user making vector search requests."""
    
    # Wait 0.5-2 seconds between requests (simulates real user behavior)
    wait_time = between(0.5, 2)
    
    @task(10)  # Weight: 10 (most common operation)
    def search_vectors(self):
        """Simulate a vector similarity search."""
        # Generate a random 1536-dim vector (OpenAI ada-002 size)
        # In real usage, this would be an actual embedding
        vector = [random.random() for _ in range(1536)]
        
        self.client.post(
            "/collections/test_collection/points/search",
            json={
                "vector": vector,
                "limit": 10
            },
            name="Vector Search"
        )
    
    @task(3)  # Weight: 3 (less common)
    def list_collections(self):
        """List all collections."""
        self.client.get("/collections", name="List Collections")
    
    @task(1)  # Weight: 1 (rare)
    def get_collection_info(self):
        """Get collection info."""
        self.client.get(
            "/collections/test_collection",
            name="Collection Info"
        )
    
    def on_start(self):
        """Called when a user starts. Create test collection if needed."""
        # Check if collection exists
        response = self.client.get("/collections")
        if response.status_code == 200:
            collections = response.json().get("result", {}).get("collections", [])
            collection_names = [c.get("name") for c in collections]
            
            if "test_collection" not in collection_names:
                # Create test collection
                self.client.put(
                    "/collections/test_collection",
                    json={
                        "vectors": {
                            "size": 1536,
                            "distance": "Cosine"
                        }
                    },
                    name="Create Collection"
                )
                
                # Insert some test data
                points = [
                    {
                        "id": i,
                        "vector": [random.random() for _ in range(1536)],
                        "payload": {"test": f"point_{i}"}
                    }
                    for i in range(100)
                ]
                
                self.client.put(
                    "/collections/test_collection/points",
                    json={"points": points},
                    name="Insert Test Data"
                )
