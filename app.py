from fastapi import FastAPI, Form
from typing import Annotated
app = FastAPI()


@app.get("/")
async def home():
    return {"message": "my top speed is  180km/h"}
@app.get("/bmw")
async def right():
    return {"message": "my  top speed is  250km/h"} 

@app.post("/register") 
def register(id: Annotated[int, Form()], name: Annotated[str, Form()]):
    return {"message":f"welcome ! {name}to the futuretech"}