from langchain.tools import tool
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import OpenAIEmbeddings

from my_agent.config import CHROMA_PATH, get_model

# from .schemas import Context

PROMPT_TEMPLATE = """
Answer the question based only on the following context:

{context}

---

Question: {question}
"""


def _get_vectorstore():
    """Get vectorstore."""
    embeddings = OpenAIEmbeddings()
    return Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)


@tool
def query_notes(question: str) -> str:
    """
    Query the user's personal notes stored in Chroma.
    Useful for retrieving knowledge from Obsidian.
    """
    db = _get_vectorstore()
    results = db.similarity_search_with_relevance_scores(question, k=3)

    if not results or results[0][1] < 0.7:
        return "No relevant information found in your notes."

    context = "\n\n---\n\n".join([doc.page_content for doc, _ in results])
    prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE).format(
        context=context,
        question=question,
    )
    # print(prompt)
    model = get_model()
    answer = model.invoke(prompt)

    # Add sources
    sources = [doc.metadata.get("source") for doc, _ in results]
    return f"{answer}\n\nSources: {sources}"


# A convenience list to export all tools
all_tools = [query_notes]
