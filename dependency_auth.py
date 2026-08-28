from fastapi import FastAPI, Depends, Header,HTTPException, Request
import time

app=FastAPI()

@app.middleware('http')
async def log_middleware(request:Request, call_next):
    print("=" * 50)
    print("Incoming Request")
    print("Method :", request.method)
    print("Path   :", request.url.path)
    
    start_time=time.time()
    response=await call_next(request)
    end_time=time.time()
    execution_time = end_time - start_time
    
    print("Completed Successfully")
    print(f"Execution Time : {execution_time:.6f} seconds")
    print("=" * 50)
    
    return response

def verify_token(token:str=Header(None)):
    if token!='mysecrettoken':
        raise HTTPException ( status_code=404, detail='unauthoize')
    return {
        'user':'authorize data'
    }
    
@app.get('/secrete_token')
def verify(user=Depends(verify_token)):
    return {
        'message':'secure data access',
        'user':user
    }