from pydantic import BaseModel

class QueryRequest(BaseModel):
    context: str