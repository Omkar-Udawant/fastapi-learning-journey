from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    #required fields with optional fields
    name:str = Annotated[str,Field(...,min_length=3,max_length=50,title="Name",description="Patient's full name",examples=["John Doe"])] # name must be between 3 and 50 characters 
    email:EmailStr # provide valid email format
    linkedin_url:AnyUrl # provide valid URL format
    age:int
    weight:Annotated[float,Field(...,gt=0,lt=300,strict=True)]
    married:Optional[bool]
    allergies:Annotated[Optional[List[str]],Field(default=None, description="List of patient's allergies",max_length=10)]# two level validation
    contact_details:Dict[str,str]#two level validation


def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print('updated')

patient_data = {'name':'John Doe','email':'john.doe@example.com','linkedin_url':'https://www.linkedin.com/in/johndoe','age': 30,'weight': 70.5,'married': True,'contact_details': {'phone': '123-456-7890'}}

patient1 = Patient(**patient_data)
# unpacked dictionary

update_patient_data(patient1)