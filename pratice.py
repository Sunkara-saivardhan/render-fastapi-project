from fastapi import FastAPI,HTTPException,Depends
from datetime import timedelta,timezone, datetime
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestFormStrict
from jose import JWTError,jwt
from passlib.context import CryptContext

app=FastAPI()

SECREAT_KEY='roopika'
ALGORTHIM='HS256'
TOKEN_EXPIRE_TIME=3

pwd_context= CryptContext(schemes=['bcrypt'], deprecated="auto")

oauth2_scheme= OAuth2PasswordBearer(tokenUrl='login')

fake_user_db={
    "saivardhan":{
        "username":"saivardhan",
        "hashed_password":pwd_context.hash('sai@123')
    }
}

def verify_password(plain_password,hashed_password):
    return pwd_context.verify(plain_password,hashed_password)

def create_token(data:dict):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc)+ timedelta(minutes=TOKEN_EXPIRE_TIME)
    to_encode.update({
        "exp": expire
    })
    token=jwt.encode(to_encode,SECREAT_KEY,algorithm=[ALGORTHIM])
    return token
    
@app.post("login")
def login(form_data:OAuth2PasswordBearer= Depends()):
    user=fake_user_db.get(form_data.username)
    if not user or not verify_password(form_data.password, user['hashed_password']):
        raise HTTPException(status_code=404, detail='invalid username or password')
    access_token=create_token({
        'sub':form_data.username
    })
    return{
        "access_token": access_token,
        "token_type":"bearer"
    }
    
def verify_token(token :str=Depends(oauth2_scheme)):
    try:
        payload= jwt.decode(token,SECREAT_KEY,algorithms=[ALGORTHIM])
        username=payload.get('sub')
        if username is None:
            raise HTTPException(status_code=401,detail="Invalid token")
        return username
    except JWTError:
        raise HTTPException(status_code=401,detail="Invalid token")
    
@app.get("/secure")
def secure(username: str=Depends(verify_token)):
    return{
        "message": f"Hello {username}, you have access to protected route",
        "user": username
    }