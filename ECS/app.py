from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello from ECS FastAPI!"}

@app.get("/echo/{text}")
def echo(text: str):
    return {"echo": text}
