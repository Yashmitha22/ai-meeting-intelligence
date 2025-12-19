from langgraph.graph import StateGraph
from app.intelligence.extractor import extract_entities
from app.memory.postgres import upsert

def ingest_node(state):
    entities = extract_entities(state["text"])
    upsert("agent_traces", {
        "id": state["id"],
        "input": state["text"],
        "output": entities
    })
    return state

graph = StateGraph(dict)
graph.add_node("ingest", ingest_node)
graph.set_entry_point("ingest")

INGESTION_GRAPH = graph.compile()
