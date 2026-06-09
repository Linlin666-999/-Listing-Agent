import warnings
warnings.filterwarnings("ignore")

import os
import shutil
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# 向量模型
embedding_model = HuggingFaceEmbeddings(model_name="BAAI/bge-small-zh")
# 向量库存放文件夹
CHROMA_DB_PATH = "./chroma_vector_db"
# 文档目录
RULES_DIR = "./data/amazon_rules"
PRODUCT_DIR = "./data/products"

def load_all_source_docs():
    doc_list = []
    splitter = RecursiveCharacterTextSplitter(chunk_size=512, chunk_overlap=50)

    def scan_folder(folder_path):
        if not os.path.exists(folder_path):
            return
        for filename in os.listdir(folder_path):
            if filename.endswith(".txt"):
                file_full = os.path.join(folder_path, filename)
                loader = TextLoader(file_full, encoding="utf-8")
                raw_docs = loader.load()
                split_docs = splitter.split_documents(raw_docs)
                doc_list.extend(split_docs)

    scan_folder(RULES_DIR)
    scan_folder(PRODUCT_DIR)
    return doc_list

def build_vector_database():
    docs = load_all_source_docs()
    if len(docs) == 0:
        print("警告：data文件夹下未找到任何txt文档！")
        return

    # 清空旧库
    if os.path.exists(CHROMA_DB_PATH):
        shutil.rmtree(CHROMA_DB_PATH)

    # 创建新向量库
    vector_db = Chroma.from_documents(
        documents=docs,
        embedding=embedding_model,
        persist_directory=CHROMA_DB_PATH
    )
    vector_db.persist()
    print("✅ 全部文档成功写入Chroma向量库")

if __name__ == "__main__":
    build_vector_database()