from dotenv import load_dotenv 
import streamlit as st 
from langchain.chat_models import init_chat_model
load_dotenv()
import os
#os.environ['GROQ_API_KEY']=os.getenv("GROQ_API_KEY")

# streamlit page setup 
st.set_page_config(
    page_title="Generative ai Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("Generative ai chatbot")


#initate chat history
if "chat_history" not in st.session_state : 
    st.session_state.chat_history=[]


# display the chat history 
for message in st.session_state.chat_history :
    with st.chat_message(message['role']) : 
        st.markdown(message["content"]) 
        
## initiate llm
llm=init_chat_model(model="groq:openai/gpt-oss-20b",temperature=0.0)

## input box
user_prompt=st.chat_input("Ask chatbot...")

if user_prompt :
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({
        "role" : "user",
        "content" : user_prompt
    })
    
    response=llm.invoke(
        input=[{
            "role" : "system",
            "content" : "Your a helpful assistant answer the questions in one line answer"
        },*st.session_state.chat_history]
    )

    assistant_response=response.content
    st.session_state.chat_history.append({
        "role" : "assistant",
        "content" : assistant_response
    })


    st.chat_message("assistant").markdown(assistant_response)




