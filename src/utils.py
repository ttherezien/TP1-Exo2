import re
import streamlit as st
from langchain_community.document_loaders import WebBaseLoader, SeleniumURLLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_classic.chains import create_history_aware_retriever, create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain

from constants import (c_MODEL_EMBEDDING_NAME,
                       c_MODEL_LLM_NAME,
                       c_API,
                       c_RANKING,
                       c_SIMILARITY,
                       c_CHUNK_SIZE,
                       c_CHUNK_OVERLAP
                       )

import os
os.environ["USER_AGENT"] = "Your App Name/1.0"   
# read url web site and store in vector data base
def get_vector_store_from_website(website_url):
                                                                         
    # load and parse the website
    loader = WebBaseLoader(website_url)
    documents = loader.load()

    # definition size of chinck and overlap
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=c_CHUNK_SIZE,
        chunk_overlap=c_CHUNK_OVERLAP,
    )
    # split the documents into chunks
    documents_chunks = text_splitter.split_documents(documents)
    # save document information nas vector on chromaDB
    embeddings = HuggingFaceEmbeddings(model_name=c_MODEL_EMBEDDING_NAME)
    vectorstore = Chroma.from_documents(documents_chunks, embeddings)
    return vectorstore

# request the vector data base
def get_context_retriever_chain(vectorstore):
    # get the llm
    llm = ChatOpenAI(
        base_url=c_API,
        api_key="lm-studio",
        model=c_MODEL_LLM_NAME
    )

    retriever = vectorstore.as_retriever(
    search_type= c_SIMILARITY,
    search_kwargs={"k": c_RANKING}
    )


    prompt = ChatPromptTemplate.from_messages([
        MessagesPlaceholder(variable_name="chat_history"),
        ("user", "{input}"),
    ])
    # reformule la question en tenant compte de l'hsitorique et recherche dans la base les réponses pertinentes
    retriever_chain = create_history_aware_retriever(llm, retriever, prompt)

    return retriever_chain

# combine result of request with historical chat and query and anwsers the question
def get_conversation_rag_chain(retriever_chain):

    # get the llm
    llm = ChatOpenAI(
        base_url=c_API,
        api_key="lm-studio",
        model=c_MODEL_LLM_NAME
    )

    prompt = ChatPromptTemplate.from_messages([
        MessagesPlaceholder(variable_name="chat_history"),
        ("user", "Reponds à la question de l'utilisateur en t'appuyant sur le contexte ci-dessous:\n\n{context}\n\n{input}"),
    ])

    stuff_documents_chain = create_stuff_documents_chain(llm, prompt)

    return create_retrieval_chain(retriever_chain, stuff_documents_chain)


def clean_response(text):
    return re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()


def get_response(user_query):

    # create conversation
    context_retriever_chain = get_context_retriever_chain(st.session_state.vector_store)
    # anwser the query
    conversation_rag_chain = get_conversation_rag_chain(context_retriever_chain)
    # faire l'inférence avec la question et le contexte précédent
    response = conversation_rag_chain.invoke({
            "chat_history" : st.session_state.chat_history,
            "input": user_query
        })

    return clean_response(response["answer"])
