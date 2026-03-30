from pydantic import BaseModel  #Pydantic is feature in FastAPI mostly used for DB related activites

class Products(BaseModel):
    id:int 
    name:str
    description:str
    price:int
    quantity:int
