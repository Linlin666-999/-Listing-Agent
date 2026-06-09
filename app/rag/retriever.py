from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

CHROMA_DB_PATH = "./chroma_vector_db"
embedding_model = HuggingFaceEmbeddings(model_name="BAAI/bge-small-zh")

def query_rag_context(question: str, top_k: int = 3) -> str:
    db = Chroma(persist_directory=CHROMA_DB_PATH, embedding_function=embedding_model)
    result_docs = db.similarity_search(question, k=top_k)
    # 拼接检索到的上下文
    context_text = "\n".join([doc.page_content for doc in result_docs])
    return context_text