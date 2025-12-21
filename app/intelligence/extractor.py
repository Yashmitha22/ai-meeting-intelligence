from langchain.chat_models import ChatOpenAI

llm = ChatOpenAI(model="gpt-4")

PROMPT = """
Extract structured data from meeting text.
Return JSON with:
requirements, action_items, decisions
"""

def extract_entities(text):
    response = llm.predict(PROMPT + "\nTEXT:\n" + text)
    return response
