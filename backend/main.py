from fastapi import FastAPI
from agent.orchestrator import process_request

app = FastAPI()

@app.get("/")
def health():
    return {"status":"running"}

@app.get("/agent")
def agent(query:str):
    return process_request(query)
