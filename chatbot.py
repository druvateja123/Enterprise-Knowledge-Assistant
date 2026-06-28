from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate

DB_PATH = "chroma_db"

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory=DB_PATH,
    embedding_function=embedding
)

retriever = db.as_retriever(search_kwargs={"k":3})

llm = OllamaLLM(model="llama3.2")

prompt = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are an Enterprise Knowledge Assistant.

Answer ONLY using the context below.

If the answer is not present in the context, reply exactly:

"I couldn't find that information in the uploaded documents."

Context:
{context}

Question:
{question}

Answer:
"""
)


def ask_question(question):

    docs = retriever.invoke(question)

    if len(docs) == 0:
        return "I couldn't find that information in the uploaded documents."

    context = "\n\n".join([doc.page_content for doc in docs])

    answer = llm.invoke(
        prompt.format(
            context=context,
            question=question
        )
    )

    sources = []

    for doc in docs:
        file = doc.metadata.get("source", "Unknown")

        page = doc.metadata.get("page", None)

        if page is not None:
            sources.append(
                f"{file} (Page {page+1})"
            )
        else:
            sources.append(file)

    sources = list(dict.fromkeys(sources))

    return (
        answer +
        "\n\n---\n\n*Sources:*\n- " +
        "\n- ".join(sources)
    )