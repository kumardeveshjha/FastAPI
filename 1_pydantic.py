from pydantic import BaseModel,EmailStr
from typing import List,Dict, Optional



class Patient(BaseModel):
     name: str
     age: int 
     email: EmailStr
     weight: float
     height: float
     married: Optional[bool] = False #or None # default value should be there 
     allergies: List[str]   # why we have imported the List and why we could not use it direct 
     contact_details: Dict[str,str]
    
#Type validation
def insert_data(patient: Patient):
     print(patient.name)
     print(patient.age)
     print(patient.weight)
     print(patient.allergies)
     print(patient.married)
     print(patient.contact_details)
     
     print('Inserted')
     
patient_info = {'name':'Devesh','age':24,'weight':64.0,'height':170,'allergies':['pollen','milk','peanut'],'contact_details':{'email':'dv@gmail','phone':'9876543'}}
patient1 = Patient(**patient_info)   # Here we are using double star to unpack the dictionary 

insert_data(patient1)

#Pdantic Data validation 

