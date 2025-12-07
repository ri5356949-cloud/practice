from fastapi import FastAPI,Cookie,Body
from typing import Annotated
from pydantic import BaseModel,Field
app = FastAPI()

class productcookie(BaseModel):
    session_id : str
    prefered_category : str | None = None
    tracking_id : str | None = None

@app.get("/product/recommendations") 
async def get_recommendations(cookies:Annotated[productcookie,Cookie()]):
    response = {"session_id":cookies.session_id}  
    if cookies.prefered_category:
        response ["message"]=f"recommendations for {cookies.prefered_category} product"
    else:
        response = f"defult recommendations for session{cookies.session_id}"
    if cookies.tracking_id:
        response ["tracking_id"] = cookies.tracking_id
    return response       


from fastapi import FastAPI,Form,UploadFile,File
from fastapi.responses import HTMLResponse
from typing import Annotated
from pydantic import BaseModel , Field
import os
import uuid
import shutil
app = FastAPI()

@app.get("/",response_class=HTMLResponse)
async def main():
    return """
    <html>
        <body>
            <h2>multiple  files upload(uploadfiles)</h2>
            <form action="/uploadfiles/" enctype="multipart/form-data"
            method="post">
                <input name= "files" type="file" multiple>
                <input type= "submit" value="upload">
            </form>
        </body>
    </html>
"""
@app.post("/uploadfiles")
async def creat_upload_file(files:Annotated[list[UploadFile],File()]):
    save_files = []
    os.makedirs("uploads",exist_ok=True)
    for file in files:
        save_path = f"uploads/{file.filename}"
        with open(save_path,"wb") as buffer:
            shutil.copyfileobj(file.file,buffer)
        save_files.append ({"filename":file.filename})    
    return   save_files 