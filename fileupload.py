from fastapi import FastAPI, UploadFile, File, HTTPException
import os
import shutil
from fastapi.staticfiles import StaticFiles

app=FastAPI()

#step-1 ensures file uploads folder exist

UPLOAD_DIR="uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

#STEP-2 static file setup
app.mount("/files", StaticFiles(directory=UPLOAD_DIR), name="files")

#step-3 upload file
@app.post("/upload")
def upload_file(file: UploadFile=File(...)):
    filename=file.filename
    if not filename:
        raise HTTPException(status_code=400, detail='file not selected')

    filename = os.path.basename(filename)
    file_path=os.path.join(UPLOAD_DIR, filename)
    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)
        
    return{
        "message":"file uploaded successfully",
        "filename":filename,
        "file_url": f"http://127.0.0.1:8000/files/{filename}"
    }
    
#step-4 get file url
@app.get("/files-info/{filename}")
def file_name(filename: str):
    filename = os.path.basename(filename)
    file_path=os.path.join(UPLOAD_DIR, filename)
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404,detail="file not found")
    
    return{
        "file_url":f"http://127.0.0.1:8000/files/{filename}"
    }
    
    
@app.get("/")
def home():
    return{"message":"file upload api running successfully"}