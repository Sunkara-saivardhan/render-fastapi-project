from fastapi import FastAPI,Path,HTTPException
import json

app=FastAPI()

def load_data():
    with open('patinents.json','r') as f:
        data=json.load(f)
    return data        

@app.get("/")
def hello():
    return {'message':'hello world'}

@app.get("/about")
def learn():
    return {'message':'i am fastapi'}

@app.get("/view")
def get_data():
    data=load_data()
    
    return data

@app.get("/view/{view_id}")
def get_data(view_id:str=Path(..., description="view_id it used to identify the paintents by patients_id")):
    data=load_data()
    
    if view_id in data:
        return data[view_id]
    raise HTTPException(status_code=404, detail='check the id')