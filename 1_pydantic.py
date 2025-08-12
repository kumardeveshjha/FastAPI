from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict, Optional, Annotated 



class Patient(BaseModel):
     
     # name: str = Field(max_length=60)
     # Advance level data validation 
     name: Annotated[str, Field(max_length=50, title ='Name of the patient', description='Give the name of the Patient in less than 50 characters', examples = ['Devesh','Nitish'])]
     age: int = Field(gt=20,lt=120, strict=True)
     email: EmailStr
     linkedIn: AnyUrl
     weight: float = Field(gt=0)
     height: float
     # married: Optional[bool] = False #or None # default value should be there 
     married: Annotated[bool, Field(default=None, description='Is the patient married or not')] #or None # default value should be there 
     allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)]  # why we have imported the List and why we could not use it direct 
     contact_details: Dict[str,str]
    
#Type validation
def insert_data(patient: Patient):
     print(patient.name)
     print(patient.age)
     print(patient.weight)
     print(patient.allergies)
     print(patient.married)
     print(patient.contact_details)
     print(patient.linkedIn)
     print('Inserted')
     
patient_info = {
     'name':'Devesh','age':24,'weight':64.0,'email': 'dev123@gmail.com','linkedIn':'http://linkedin.com/12234','height':170,'allergies':['pollen','milk','peanut'],'contact_details':{'email':'dev123@gmail.com','phone':'9876543'}}
patient1 = Patient(**patient_info)   # Here we are using double star to unpack the dictionary 

insert_data(patient1)

#Pdantic Data validation 



