from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    zip_code: str

class Patient(BaseModel):
    name: str
    gender: str = 'Male'
    age: int
    address:  Address

address_data = {'city': 'New York', 'state': 'NY', 'zip_code': '10001'}
patient_address = Address(**address_data)

patient_data = {'name': 'John Doe', 'age': 30, 'address': patient_address}
patient1 = Patient(**patient_data)

temp = patient1.model_dump(exclude_unset=True) #convets pydantic model to dictionary
#convets pydantic model to dictionary
print(temp)
print(type(temp))