from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from agents.ollama_client import OllamaLLM

MATERIALS_DIR = "data/materials"
PERSIST_DIR = "data/chroma"

def build_index():
    loader = PyPDFDirectoryLoader(MATERIALS_DIR)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=150)
    chunks = splitter.split_documents(docs)
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectordb = Chroma.from_documents(chunks, embeddings, persist_directory=PERSIST_DIR)
    vectordb.persist()
    return vectordb

def answer_question(question):
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectordb = Chroma(persist_directory=PERSIST_DIR, embedding_function=embeddings)
    docs = vectordb.similarity_search(question, k=4)
    context = "\n\n".join(d.page_content for d in docs)
    prompt = f"Ответь на вопрос, опираясь на материалы:\n{context}\n\nВопрос: {question}"
    llm = OllamaLLM(temperature=0.2)
    response = llm.invoke(prompt)
    sources = list({d.metadata.get("source", "") for d in docs})
    return response.content, sources