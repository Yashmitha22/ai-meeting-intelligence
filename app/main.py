from app.audio.assembly_stream import start_stream
from app.graph.ingestion_graph import INGESTION_GRAPH
import uuid

def on_transcript(text):
    INGESTION_GRAPH.invoke({
        "id": str(uuid.uuid4()),
        "text": text
    })

if __name__ == "__main__":
    start_stream(on_transcript)
