from pydantic import BaseModel
from typing import Optional

class Documentcreate(BaseModel):
    name:str
    description:Optional[str]=None

class DocumentResponse(BaseModel):
    id:int
    name:str
    description:Optional[str]=None

    model_config={
         "from_attributes": True

    }