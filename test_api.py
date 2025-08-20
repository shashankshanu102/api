from fastapi import FastAPI

app = FastAPI() # creating an instance of FastAPI

@app.get("/add") # endpoint with parameters
def add(a: int, b: int):
    return {"result": a + b}

@app.get("/") # root endpoint
def read_root():
    return {"message": "Hello, World!"}