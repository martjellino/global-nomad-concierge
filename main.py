from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from agent import get_agent_executor
import os
import uvicorn

app = FastAPI(title="Smart Global Nomad Travel Concierge API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

agent_executor = get_agent_executor()

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        print(f"\n[REQUEST] Received message: {request.message}")
        if not os.getenv("OPENAI_API_KEY"):
            error_msg = "Error: OPENAI_API_KEY is not set. Please add it to your environment or .env file."
            print(f"[ERROR] {error_msg}")
            return ChatResponse(response=error_msg)
            
        print("[AGENT] Processing with LangChain...")
        result = agent_executor.invoke({"input": request.message})
        print(f"[RESPONSE] Sending answer back to client.")
        return ChatResponse(response=result["output"])
    except Exception as e:
        print(f"[ERROR] An unexpected error occurred: {str(e)}")
        return ChatResponse(response=f"An error occurred: {str(e)}")

# Create static directory if it doesn't exist
os.makedirs("static", exist_ok=True)

# Serve static files for the frontend
app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
