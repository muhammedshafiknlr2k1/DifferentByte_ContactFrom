from pydantic import BaseModel

class ContactSchema(BaseModel):
    id : int
    name : str
    email : str
    message : str

    