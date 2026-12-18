from fastapi import FastAPI

app = FastAPI()

@app.get("/msg")
def home():
    return{
        "meaasge": "Welcome to FastAPI",
        "status": "Success"
    }