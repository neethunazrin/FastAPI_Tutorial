from enum import Enum

class PostType(str,Enum):
    TEXT="text"
    IMAGE="image"
    VIDEO="video"

class PostStatus(str,Enum):
    DRAFT="draft"
    PUBLISHED="published"
    ARCHIVED="archived"

