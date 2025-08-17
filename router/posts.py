from fastapi import FastAPI,APIRouter,Depends,status
from models.model import *
from models.schemas import *
from database import *
from sqlalchemy.orm import Session
from security import *
from typing import List

post_router=APIRouter(prefix='/posts',tags=['posts'])


@post_router.post('/new/post')
async def create_user_post(
    req:PostCreate,
    user:User=Depends(get_current_active_user)
    ,db:Session=Depends(connect)):
    post=Post(title=req.title,image=req.image,
              description=req.description,created_at=req.created_at,user_id=user.id)
    db.add(post)
    db.commit()
    db.refresh(post)
    return {'message':'post created successfully'}


@post_router.post('/like')
async def like_a_post(id:int,db:Session=Depends(connect),
                    user:User=Depends(get_current_active_user)):
    
    post=db.query(Post).filter(Post.id==id).first()
    if not post:
        raise HTTPException(status_code=404,detail="post not found")
    if user in post.liked_by:
        raise HTTPException(status_code=404,detail="user already liked a post")
    post.liked_by.append(user)
    db.commit()
    db.refresh(post)
    return {"message":'user has liked a post'}
    
    
@post_router.get('/all',response_model=List[PostBase])
async def get_all_post(db:Session=Depends(connect),user:User=Depends(get_current_active_user)):
    posts=db.query(Post).filter(Post.user_id==user.id).all()
    return posts 

@post_router.get("/{id}")
async def get_one_post(id:int,db:Session=Depends(connect),user:User=Depends(get_current_active_user)):
    post=db.query(Post).filter(Post.id==id).first()
    return post 


@post_router.get('/all/likes')
async def get_all_post_likes(id:int,db:Session=Depends(connect)):
    post=db.query(Post).filter(Post.id==id).first()
    return post.liked_by