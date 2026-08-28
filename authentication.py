from fastapi import FastAPI,HTTPException,Depends,Header
from jose import jwt
from datetime import datetime, timedelta, timezone

app=FastAPI()

SECRET_KEY='saivardhan'

ALGORTHIM='HS256'

#CREATE TOKEN
def create_token(data:dict):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({
        'exp':expire
    })
    token=jwt.encode(to_encode, SECRET_KEY,algorithm=ALGORTHIM)
    
    return token

#login api token
@app.post("/login")
def login(username:str,password:str):
    if username !='saivardhan' or password!='sai@123':
        raise HTTPException (status_code=404, detail='invalid user and password')
    token= create_token({
        'sub':username
    })
    return {"access_token":token}

#token verification
def verify_token(token:str=Header(None)):
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORTHIM])
        return payload
    except:
        raise HTTPException(status_code=404,detail='token expired')
    
    
#protected route
@app.get("/secure")
def secure_data(user=Depends(verify_token)):
    return {
        'message':"secured data accessed",
        "user":user
    }