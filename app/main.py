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