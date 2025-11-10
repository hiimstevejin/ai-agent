import os
import shutil

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from .config import CHROMA_PATH, DATA_PATH


def load_documents():
    loader = DirectoryLoader(
        DATA_PATH,
        glob="**/*.mdx",
        loader_cls=TextLoader,
        loader_kwargs={"encoding": "utf-8"},
    )
    return loader.load()


def split_documents(documents: list[Document]):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=50,
        length_function=len,
        add_start_index=True,
    )
    return splitter.split_documents(documents)


def save_documents(chunks: list[Document]):
    if os.path.exists(CHROMA_PATH):
        shutil.rmtree(CHROMA_PATH)

    db = Chroma.from_documents(
        chunks, OpenAIEmbeddings(), persist_directory=CHROMA_PATH
    )
    print(f"✅ Indexed {len(chunks)} chunks into {CHROMA_PATH}.")


def rebuild_index():
    docs = load_documents()
    chunks = split_documents(docs)
    save_documents(chunks)
