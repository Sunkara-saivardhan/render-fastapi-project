from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, AnyUrl,Field, validate_email, field_validator,computed_field
from typing import Optional,Annotated

app=FastAPI()

class patinet(BaseModel):
    name:Annotated[str, Field(max_length=50,title='name of the patient')]
    age:int=Field(gt=18,lt=60) # field is used to put specfic conditon like name should not be more 50 words
    height:float
    weight:float
    email:EmailStr
    linkdlin_url: Optional[AnyUrl]=None
    
    @field_validator('email')
    @classmethod
    def email_validator(cls,value):
        valid_domains=['hdfc.com','sbi.com']
        domain_name=value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError('not a valid email')
        else:
            return value
        
    @computed_field
    @property
    def bmi(self)-> float:
        bmi=round(self.weight/(self.height**2),2)
        return bmi
patients=[]
    
@app.post("/patients")
def post_data(patinet:patinet):
    patients.append(patinet)
    return {'message':' hi pydantic',"data":patinet}

@app.get("/patients")
def get_data():
    return {"patinets": patients}