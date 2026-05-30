from langchain.chat_models import ChatOpenAI
from app.config import OPENROUTER_API_KEY
from langchain.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from app.product_loader import load_products

def create_chatbot():
    docs=load_products()
    embeddings=HuggingFaceEmbeddings()
    vectorstore=FAISS.from_documents(docs,embeddings)
    retriever=vectorstore.as_retriever(search_kwargs={"k":3})

    llm=ChatOpenAI(
        temperature=0.2,
        model="gpt-3.5-turbo",
        openrouter_api_key=OPENROUTER_API_KEY
    )
    qa_chain=RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        return_source_documents=True
    )
    return qa_chain