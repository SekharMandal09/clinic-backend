from fastapi import FastAPI,status,HTTPException
from pydantic import BaseModel,EmailStr,Field

app=FastAPI()

patients=[]
next_patient_id=1

class Patient(BaseModel):
    name:str=Field(min_length=2)
    age:int=Field(ge=0,le=120)
    phone:str=Field(pattern=r"^[0-9]{10}$")
    disease:str
    email:EmailStr

def find_patient(patient_id:int):
    for patient in patients:
        if patient["id"]==patient_id:
            return patient

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Patient not found"
    )


@app.get("/greet")
def greetings():
    return "welcome to our clinic"

@app.post("/patients",status_code=status.HTTP_201_CREATED)
def create_patient(patient:Patient):
    global next_patient_id
    patient_details=patient.model_dump()
    patient_details["id"]=next_patient_id
    patients.append(patient_details)
    next_patient_id+=1
    return {"message":"Patient details received successfully",
            "patient_details":patient_details}

@app.get("/patients")
def get_patients():
    return patients

@app.get("/patients/{patient_id}",status_code=status.HTTP_200_OK)
def get_patient(patient_id:int):
    return find_patient(patient_id)
    

@app.delete("/patients/{patient_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_patient(patient_id:int):
    patient=find_patient(patient_id)
    patients.remove(patient)
    return 

@app.put("/patients/{patient_id}",status_code=status.HTTP_200_OK)
def update_patient(patient_id:int,updated_patient:Patient):
    patient=find_patient(patient_id)
    updated_details=updated_patient.model_dump()
    updated_details["id"]=patient_id
    patient.update(updated_details)
    return patient
    