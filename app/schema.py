from datetime import datetime 

from pydantic import BaseModel , Field


class UrlIN(BaseModel):
    original_url: str = Field(min_length=1 , max_length=2000)


class Url(UrlIN):

    id: int
    short_url : str
    clicks:  int
    created: datetime


class Ask(BaseModel):
    question: str = Field(min_length=1 , max_length=350)
    




