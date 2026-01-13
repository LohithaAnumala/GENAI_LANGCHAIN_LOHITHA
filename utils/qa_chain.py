from langchain_community.embeddings import TFIDFEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import HuggingFacePipeline
from langchain.chains import RetrievalQA
from transformers import pipeline

def create_qa_chain(docs):
    # Lightweight embeddings (CPU safe)
    embeddings = TFIDFEmbeddings()

    vectorstore = FAISS.from_documents(docs, embeddings)

    llm_pipeline = pipeline(
        "text2text-generation",
        model="google/flan-t5-base",
        max_new_tokens=200
    )

    llm = HuggingFacePipeline(pipeline=llm_pipeline)

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=vectorstore.as_retriever()
    )

    return qa_chain
