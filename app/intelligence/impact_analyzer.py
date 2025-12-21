from langchain.chat_models import ChatOpenAI

llm = ChatOpenAI(model="gpt-4")

def analyze(change, dependencies):
    prompt = f"""
    Analyze impact of change: {change}
    Dependencies: {dependencies}
    """
    return llm.predict(prompt)
