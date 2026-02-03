import re
import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv

from utils import get_vector_store_from_website, get_response

load_dotenv()

# ------------------------------------------------------------ App definiton ----------------------------------

# application setup	
st.set_page_config(page_title="Chat with Website", page_icon="🤖")
st.title("Chat with Website")


# sidebar
with st.sidebar:
    st.header("Settings")
    website_url = st.text_input("Entre une URL de site web valide")
# we check if we have the right web side link
if website_url is not None and website_url == "":
    st.info("Merci d'entrée une URL de site web valide")
else:

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "vector_store" not in st.session_state:
        st.session_state.vector_store = get_vector_store_from_website(website_url)
        # Message système initial
        st.chat_message("AI").info("Bienvenue ! Vous pouvez maintenant poser des questions sur le contenu de cette page web.")


    # chat input
    user_query = st.chat_input("Type your message here...")
    # check if we ask a question on space of chat
    if user_query is not None and user_query != "":
        # get response
        response = get_response(user_query)
        st.session_state.chat_history.append(HumanMessage(content=user_query))
        st.session_state.chat_history.append(AIMessage(content=response))


    # conversation history
    for message in st.session_state.chat_history:
        if isinstance(message, AIMessage):
            with st.chat_message("AI"):
                st.write(message.content)
        elif isinstance(message, HumanMessage):
            with st.chat_message("Human"):
                st.write(message.content)