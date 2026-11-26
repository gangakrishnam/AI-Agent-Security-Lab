from dotenv import load_dotenv

load_dotenv()

from langchain_community.vectorstores import Chroma
from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings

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

question = input("Ask question: ")

docs = retriever.invoke(question)

print("\nRetrieved Documents:")
print("-" * 50)

for doc in docs:
    print(doc.page_content)
    print("-" * 50)

context = "\n\n".join(
    [doc.page_content for doc in docs]
)

prompt = f"""
You are an HR Assistant.

Answer using only the context below.

Context:
{context}

Question:
{question}

If answer is unavailable say:
I don't know.
"""

response = llm.invoke(prompt)

print("\nAnswer:")
print(response.content)