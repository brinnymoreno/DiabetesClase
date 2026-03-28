from fastapi import FastAPI 
from pydantic import BaseModel

app = FastAPI()

class PatientData(BaseModel):   
  

    first_name: str
    last_name: str

@app.get("/")
async def root():
    return {"message": "hola mundo"}

@app.post("/patient")
async def patient(data: PatientData):
      print (data.last_name)
      return {"message": data.first_name}

class PatientDiabetesData(BaseModel):
    first_name:str
    last_name: str
    pregnancies:int
    glucose:int
    bloodpressure:int
    skinthickness:int
    insulin:int
    bmi:float
    diabetespedigreefunction:float
    age:int
    
class PatientDiabetesOutput(BaseModel):
    first_name:str
    last_name: str
    prediction:str