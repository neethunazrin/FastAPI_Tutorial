from fastapi import FastAPI, HTTPException
from src.schemas import Post
from datetime import datetime

app = FastAPI()


@app.get("/hello-name")
def hello_name():
    return {"user": "hello hello  neethunazrin"}


text_posts = {"1": {"name": "san", "post_type": "text", "update_ts": "2025-09-08 11:11:45"}}
print(text_posts.values())

print("listed values"+str(list(text_posts.values())[0]))
print(len(text_posts.values())

      )
print()

@app.get("/posts")
def get_posts():
    return text_posts

# query params for filteration .
@app.get("/posts/limit")
def get_limited_posts(num: int):
    if num>=0:
        return list(text_posts.values())[:num]
    return text_posts


@app.get("/posts/{id}")
def get_post(id: str):
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found")
    return text_posts[id]





# post
@app.post("/posts")
def create_post(post: Post):
    new_id=str(
        max((int(k) for k in text_posts),default=0) + 1
    )
    text_posts[new_id]={"name":post.name,"post_type":post.post_type,"update_ts":datetime.now()}
    return text_posts
