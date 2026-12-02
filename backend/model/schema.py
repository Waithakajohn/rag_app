from pydantic import Basemodel,Field,ConfigDict

class Fileschema(Basemodel):
    filename: str = Field(min_length=1)
    content: str = Field(min_length=1)

   

