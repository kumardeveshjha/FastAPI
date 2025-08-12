from pydantic import BaseModel,Field,EmailStr,AnyUrl,field_validator
from typing import Dict,List,Optional,Annotated

class Patient(BaseModel):
     name: str
     email: EmailStr
     age: int
     weight: float
     height: int
     allergies: List[str]
     contact_details: Dict[str,str]
     
     @field_validator('email')  # It is always a class method 
     @classmethod 
     def email_validator(cls,value):
          valid_domain = ['hdfc.com','icici.com']
          #abc@gmail.com
          domain_name = value.split('@')[-1]
          
          if domain_name not in valid_domain:
               raise ValueError('Not a valid domain')
          return value
    
    
    #Name tarnsformation
     @field_validator
     @classmethod
     def transform_name(cls,value):
          return value.upper()
     
     
     

def update_Patient(patient: Patient):
     print(patient.name) 
     print(patient.email) 
     print(patient.age) 
     print(patient.weight) 
     print(patient.height) 
     print('Updated')
     
patient_details = {'name':'Dev',"age":24,"email":'email@gmail.com','weight':56,'height':120,'contact_details':["address":'70,Agra',"contact":'902345556']}
     
patient1 = Patient(**patient_details)

update_Patient(patient1)
     
     