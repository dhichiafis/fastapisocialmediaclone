from fastapi import APIRouter,Depends,WebSocket
from database import *
from sqlalchemy.orm import Session 
from models.model import *
from models.schemas import *
from security import *


comments_router=APIRouter(prefix='/comments',tags=['comments'])


@comments_router.post('/create/comment')
async def create_comment_on_post(id:int,req:CommentCreate,
    db:Session=Depends(connect),
    user:User=Depends(get_current_active_user)):
    post=db.query(Post).filter(Post.id==id).first()
    comment=Comment(comments=req.comments,created_at=req.created_at,post_id=post.id,user_id=user.id)
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return {"message":'comment created successfully'}
@comments_router.get('/all')
async def get_all_comments(db:Session=Depends(connect)):
    comments=db.query(Comment).all()
    return comments
