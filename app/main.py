from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def index():
    return {"message": "Hello World"}

@app.get('/health')
def checkhealth():
    return {"status": "ok"}
