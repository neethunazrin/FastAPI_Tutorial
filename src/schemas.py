from pydantic import BaseModel,Field
from datetime import datetime
from typing import Dict
from src.enum import PostType,PostStatus
class Post(BaseModel):
    name:str =Field(min_length=3,max_length=30)
    post_type:str=Field(min_length=3,max_length=40)
    status:PostStatus=PostStatus.DRAFT
    update_ts:datetime | None=Field(default=None)


Posts=Dict["str",Post]


class PostValidatePostType(BaseModel):
    name:str =Field(min_length=3,max_length=30)
    post_type:PostType=Field(min_length=3,max_length=40)
    status:PostStatus
    update_ts:datetime | None=Field(default=None)





