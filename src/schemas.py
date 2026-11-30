from pydantic import BaseModel,Field
from datetime import datetime
from typing import Dict

class Post(BaseModel):
    name:str =Field(min_length=3,max_length=30)
    post_type:str=Field(min_length=3,max_length=40)
    update_ts:datetime | None=Field(default=None)


Posts=Dict["str",Post]

# restrict post_type with audio,text,video types using Enum class.
from enum import Enum
class PostType(str,Enum):
    TEXT="text"
    VIDEO="video"
    AUDIO="audio"

class PostValidatePostType(BaseModel):
    name:str =Field(min_length=3,max_length=30)
    post_type:PostType=Field(min_length=3,max_length=40)
    update_ts:datetime | None=Field(default=None)





