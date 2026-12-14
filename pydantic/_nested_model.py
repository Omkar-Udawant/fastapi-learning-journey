from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    zip_code: str

class Patient(BaseModel):
    name: str
    gender: str
    age: int
    address:  Address

address_data = {'city': 'New York', 'state': 'NY', 'zip_code': '10001'}
patient_address = Address(**address_data)

patient_data = {'name': 'John Doe', 'gender': 'Male', 'age': 30, 'address': patient_address}
patient1 = Patient(**patient_data)
print(patient1)
print(patient1.address.city)