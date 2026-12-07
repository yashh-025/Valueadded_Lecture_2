from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

class para(BaseModel):
    num1:int
    num2:int

@app.get("/health")
def health():
    return {
        "message" :"Everything is not fine"
    }

@app.post("/add")
def add(data:para):
    return{
        "result":data.num1 + data.num2
    }


@app.post("/mul")
def mul(data:para):
    return{
        "result":data.num1 * data.num2
    }

@app.post("/sub")
def sub(data:para):
    return{
        "result":data.num2 - data.num2
    }

@app.post("/div")
def div(data:para):
    return {
        "return":data.num1//data.num2
    }