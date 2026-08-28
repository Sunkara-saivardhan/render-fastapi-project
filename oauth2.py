from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import (OAuth2PasswordBearer,OAuth2PasswordRequestForm)
from jose import JWTError, jwt
from datetime import datetime, timedelta, timezone
from passlib.context import CryptContext

app = FastAPI()

# JWT configuration
SECRET_KEY = "saivardhan"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE = 30

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"],deprecated="auto")

# OAuth2
oauth2_scheme = OAuth2PasswordBearer( tokenUrl="login")

# Fake database
fake_user_db = {
    "saivardhan": {
        "username": "saivardhan",
        "hashed_password": pwd_context.hash("sai@123")
    }
}


# Verify password
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password,hashed_password)

# Create JWT
def create_token(data: dict):
    to_encode = data.copy()
    expire = (datetime.now(timezone.utc)+ timedelta(minutes=ACCESS_TOKEN_EXPIRE))
    to_encode.update({
        "exp": expire
    })
    token = jwt.encode(to_encode, SECRET_KEY,algorithm=ALGORITHM )
    return token


# Login
@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = fake_user_db.get(form_data.username)
    if not user or not verify_password(form_data.password,user["hashed_password"]):
        raise HTTPException(status_code=401,detail="Invalid username or password")
    access_token = create_token({
        "sub": form_data.username
    })
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# Verify token
def verify_token(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        username = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401,detail="Invalid token")
        return username
    except JWTError:
        raise HTTPException(status_code=401,detail="Invalid token")

# Protected route
@app.get("/secure")
def protected_route(username: str = Depends(verify_token)):
    return {
        "message": f"Hello {username}, you have access to protected route",
        "user": username
    }