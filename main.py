from fastapi import FastAPI
from routers import diabetes_routers
from schemas.diabetes_schema import PatientData

app = FastAPI()
app.include_router(diabetes_routers.router)

@app.get("/")
async def root():
    return {"message": "hola mundo"}

@app.post("/patient")
async def patient(data: PatientData):
    print(data.last_name)
    return {"message": data.first_name}