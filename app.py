from fastapi import FastAPI
from pydantic import BaseModel
from ai import chain_with_message

app=FastAPI()

class ChatRequest(BaseModel):
    message:str
    session_id:str


@app.post("/chat")
def chat(req: ChatRequest):
    try:
        response = chain_with_message.invoke(
            {"input": req.message},
            config={"configurable": {"session_id": req.session_id}}
        )

        print("✅ RESPONSE:", response)

        return {"response": response.content}

    except Exception as e:
        import traceback
        traceback.print_exc()   # 🔥 FULL ERROR
        return {"error": str(e)}