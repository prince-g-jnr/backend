from fastapi import FastAPI
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import uvicorn
import os
from typing import Optional

load_dotenv()

app = FastAPI(title="Simple FastAPI App", version="1.0.0")
data=[
    {"name": "Sam Larry", "age": 20, "track": "AI Developer"},
    {"name": "Bahubali", "age": 21, "track": "Backend Developer"},
    {"name": "John Doe", "age": 22, "track": "Frontend Developer"}
]

class Item(BaseModel):
    name: str = Field(..., example="Perpetual")
    age: int = Field(..., example=25)
    track: str = Field(..., example="Fullstack Developer")

@app.get("/", description="This endpoint just returns a welcome message")
def root():
    return {"Message": "Welcome to my FastAPI Application"}

@app.get("/get-data")
def get_data():
    return data

@app.post("/create-data")
def create_data(req: Item):
    data.append(req.model_dump())
    return {"Message": "Data Received", "Data": data}

@app.put("/update-data/{id}")
def update_data(id: int, req: Item):
    data[id] = req.model_dump()
    print(data)
    return {"Message": "Data Updated", "Data": data}

@app.patch("/patch_data/{id}")
def patch_data(id: int, name: Optional[str] = None, age: Optional[int] = None, track: Optional[str] = None):
    for i in range(len(data)):
        if i == id -1:
            if name is not None:
                data[i]["name"] = name
            if age is not None:
                data[i]["age"] = age
            if track is not None:
                data[i]["track"] = track
            return f"Data Updated successfully. {data[i]}"
        return "Data not found"

@app.delete("/delete_data")
def delete_data(id: int):
    for i in range(len(data)):
        del data[i]
        return "Data delete successfully"
    return "Data not found"

if __name__ == "__main__":
    uvicorn.run(app, host=os.getenv("host"), port=int(os.getenv("port")))