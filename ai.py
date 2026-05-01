from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_groq import ChatGroq
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory



llm = ChatGroq(
    groq_api_key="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",  
    model_name="llama-3.1-8b-instant",           
)


prompt=ChatPromptTemplate.from_messages(
    [
        ("system", """
You are a helpful medical assistant.

Rules:
- Give general health advice only
- Do NOT give diagnosis
- Always suggest consulting a doctor
"""),
      MessagesPlaceholder(variable_name="history"),
        ("user","{input}")
    ]
)

chain=prompt|llm

store={}

def session_history(session_id:str):
    if session_id not in store:
        store[session_id]=InMemoryChatMessageHistory()
    return store[session_id]


chain_with_message=RunnableWithMessageHistory(
    chain,
    session_history,
    input_messages_key="input",
    history_messages_key="history"

)


