from fastapi import FastAPI,Path,HTTPException,Query

import json

app = FastAPI()

#helper function 
def load_data():
     with open('patient.json','r') as f:
          data = json.load(f)
     return data

# using decorator 
@app.get("/")
def hello():
     return {"message": "Patient Management API"}

@app.get("/about")
def about():
     return {"Message": "We are the patient management APIs"}

@app.get("/connect")
def connect():
     message = {
          "Name": "Kumar Devesh Jha",
          "Email": "devjha@gmail.com",
          "LinkedIn": "https://www.linkedin.com/in/kumar-devesh-jha-1b0a4b1b2/",
     }
     return message
 
@app.get('/view')
def view():
     data = load_data()
     return data

@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = Path(..., description = 'ID pf the patient from DB', example ='P001')):
     data = load_data()
     
     if patient_id in data:
          return data[patient_id]
     raise HTTPException(status_code = 404, details='Patient not Found')

@app.get('/sort')
def sort_patients(sort_by: str = Query(..., description="Sort on thae basis of height,weight and mass"), order: str = Query('abc',description='Sort in asc order')):
      
      valid_field = ['height','weight','bmi']
      if sort_by not in valid_field:
         raise HTTPException(status_code =400,details='invalid field select from {valid_field}')
      
      if order not in ['abc','desc']:
           raise HTTPException(status_code=400, details="Wrong Order")
      data = load_data()
      
      sort_order = True if order =='desc' else False
      
      sorted_data = sorted(data.values(), key = lambda x: x.get(sort_by, 0), reverse = sort_order)
      
      return sorted_data
           

     
     


     
     
     
     
     
      

 