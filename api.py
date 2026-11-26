from fastapi import FastAPI
from pydantic import BaseModel

from dotenv import load_dotenv

from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_openai import ChatOpenAI

load_dotenv()

app = FastAPI()

vectorstore = Chroma(
    persist_directory="vectordb",
    embedding_function=OpenAIEmbeddings()
)

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 1}
)

llm = ChatOpenAI(
    model="gpt-4o-mini"
)


class Question(BaseModel):
    question: str


@app.post("/chat")
def chat(data: Question):

    docs = retriever.invoke(data.question)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
You are an HR assistant.

Answer only using the context below.

Context:
{context}

Question:
{data.question}

If the answer isn't in the context,
say:
I don't know.
"""

    response = llm.invoke(prompt)

    return {
        "answer": response.content
    }