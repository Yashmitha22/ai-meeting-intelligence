from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
import uuid

client = QdrantClient(url="http://localhost:6333")

COLLECTION = "meeting_memory"

def store_embedding(vector, payload):
    point = PointStruct(
        id=str(uuid.uuid4()),
        vector=vector,
        payload=payload
    )
    client.upsert(collection_name=COLLECTION, points=[point])
