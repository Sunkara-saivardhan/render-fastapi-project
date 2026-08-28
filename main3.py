from fastapi import FastAPI,HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel,computed_field,Field
from typing import Annotated,Literal
import json

app=FastAPI()

class patients(BaseModel):
    id: Annotated[int, Field(..., description='enter patient id')]
    name: Annotated[str, Field(..., description=' enter patient name')]
    age : Annotated[int, Field(...,gt=0,lt=100, description='enter patient age')]
    gender: Literal["male","female",'others']
    height:Annotated[float, Field(..., gt=0, description="enter patient height in meters" )]
    weight:Annotated[float, Field(...,gt=0, description="enter weight in kgs")]
    
    @computed_field
    @property
    def bmi(self) -> float:
        bmi= round(self.weight / (self.height ** 2), 2)
        return bmi

    @computed_field
    @property
    def verdict(self) ->str:
        if self.bmi< 18.5:
            return 'underweight'
        elif self.bmi<30:
            return 'normal'
        else:
            return 'overweight'
        
def load_data():
    with open('patinents.json','r') as f:
        data=json.load(f)
    return data      

def save_data(data):
    with open('patinents.json','w') as f:
        json.dump(data,f)

@app.post("/add")
def add_data(patient:patients):
    data=load_data()
    if patient.id in data:
        raise HTTPException(status_code=400, detail='patient already exist')
    data[patient.id]=patient.model_dump(exclude=['id'])
    save_data(data)
    
    return JSONResponse(status_code=200, content='data add succsefully')