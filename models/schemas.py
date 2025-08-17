from pydantic import BaseModel
from datetime import datetime
from typing import List 
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None

        
class PermissionCreate(BaseModel):
    name:str 
    
class PermissionBase(PermissionCreate):
    id:int 
    class Config:
        orm_mode=True
        
class RoleCreate(BaseModel):
    name:str 
    
    
class RoleBase(RoleCreate):
    id:int 
    permissions:List[PermissionBase]=[]
    
    class Config:
        orm_mode=True 
        
class ProfileCreate(BaseModel):
    title:str 
    image:str 
    bio:str 
    created_at:datetime 
    updated_at:datetime  

class ProfileBase(ProfileCreate):
    id:int 
    user_id:int 
    class Config:
        orm_mode=True 

class CommentCreate(BaseModel):
    comments:str 
    created_at:datetime 
    
class CommentBase(CommentCreate):
    id:int 
    user_id:int 
    post_id:int 
    class Config:
        orm_mode=True 
        

class PostCreate(BaseModel):
    title:str 
    image:str 
    description:str 
    created_at:datetime
    
class PostBase(PostCreate):
    id:int 
    user_id:int 
    comments:List[CommentBase]=[]
    class Config:
        orm_mode=True
        
class NormalUserCreate(BaseModel):
    username:str
    password:str 
    
class UserCreate(BaseModel):
    username:str 
    
    
class UserAdmin(BaseModel):
    admin:UserCreate
    password:str
    role:RoleCreate

class UserBase(UserCreate):
    id:int
    role_id:int 
    comments:List[CommentBase]=[]
    post:List[PostBase] =[]
    class Config:
        orm_mode=True 
        


    