from fastapi import FastAPI,Path,HTTPException,Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field,computed_field
from typing import Annotated,Literal
import json

app = FastAPI()

class Patient(BaseModel):


    id: Annotated[str, Field(..., description="The ID of the patient in the DB", example='P001')]
    name: Annotated[str, Field(..., description="The name of the patient", example='John Doe')]
    city: Annotated[str, Field(..., description="The city where the patient lives", example='New York')]
    age: Annotated[int, Field(...,gt=0,lt=150, description="The age of the patient", example=30)]
    gender: Annotated[Literal["Male", "Female", "Other"], Field(..., description="The gender of the patient", example='Male')]
    height: Annotated[float, Field(...,gt=0, description="The height of the patient in cm", example=175.5)]
    weight: Annotated[float, Field(...,gt=0, description="The weight of the patient in kg", example=70.5)]



    @computed_field
    @property
    def bmi(self) -> float:
        bmi = self.weight / ((self.height / 100) ** 2)
        return round(bmi, 2)


    @computed_field
    @property
    def verdict(self) -> str:
        bmi = self.bmi
        if bmi < 18.5:
            return "Underweight"
        elif 18.5 <= bmi < 24.9:
            return "Normal weight"
        elif 25 <= bmi < 29.9:
            return "Overweight"
        else:
            return "Obesity"



def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)
    return data

def save_data(data):
    with open('patients.json','w') as f:
        json.dump(data,f,indent=4)

@app.get("/")
def hello():
    return {"message": "Patient Management System API!"}

@app.get('/about')
def about():
    return {"message": " A full-featured Patient Management System"}

@app.get('/view')
def view():
    data = load_data()
    return data

@app.get('/patient/{patient_id}')
def view_patient(patient_id:str = Path(...,description="The ID of the patient in the DB",example='P001')):
    
    # load all the patients
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404,detail=f"Patient with ID {patient_id} not found")

@app.get('/sort')
# ... MEANS THAT THE PARAMETER IS REQUIRED
def sort_patients(
    sort_by: str = Query(..., description="Sort on the basis of height, weight or bmi"),
    order: str = Query("asc", description="Order of sorting, asc or desc")
):
    valid_fields = ['height', 'weight', 'bmi']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid fields select from {valid_fields}")
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail="Invalid order select from ['asc','desc']")

    data = load_data()
    sort_order = order == 'desc'
    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sort_order)
    return sorted_data

@app.post('/create')
def create_patient(patient: Patient):
    #load existing data
    data = load_data()

    #check if patient already exists
    if patient.id in data:
        raise HTTPException(status_code=400, detail=f"Patient with ID {patient.id} already exists")


    #new patient data added to the existing data
    data[patient.id] = patient.model_dump(exclude = ['id'])
    # convert pydantic object to dictionary

    #save the updated data back to the file
    save_data(data)

    return JSONResponse(status_code=201, content={"message": f"Patient with ID {patient.id} created successfully!"})
