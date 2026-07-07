from fastapi import FastAPI, UploadFile, File, Request
from app.file_service import upload_file
from fastapi.templating import Jinja2Templates


app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(request, "index.html")


@app.post("/upload")
def upload(file: UploadFile = File(...)):
    
    key = upload_file(file)
    
    return key
