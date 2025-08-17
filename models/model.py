from sqlalchemy import Table,Column,Integer,String,Text,ForeignKey,DATETIME,BOOLEAN
from sqlalchemy.orm import relationship
from database import *

'''
our social media has teh following roles admin user guest moderator 

'''
class Role(Base):
    __tablename__='roles'
    id=Column('id',Integer,primary_key=True)
    name=Column('name',String)  
    permission=relationship('Permission',secondary='permissionrole',back_populates='role')
    user=relationship('User',back_populates='role')   
    
     
class Permission(Base):
    __tablename__='permissions'
    id=Column('id',Integer,primary_key=True)
    name=Column('name',String,unique=True)
    role=relationship('Role',secondary='permissionrole',back_populates='permission')
    
    
class PermissionRole(Base):
    __tablename__='permissionrole'
    role_id=Column('role_id',ForeignKey('roles.id'),primary_key=True)
    permission_id=Column('permission_id',ForeignKey('permissions.id'),primary_key=True)    

class Likes(Base):
    __tablename__='likes'
    user_id=Column('user_id',Integer,ForeignKey('users.id'),primary_key=True)
    post_id=Column('post_id',Integer,ForeignKey('posts.id'),primary_key=True)

follows = Table(
    'follows',
    Base.metadata,
    Column('follower_id', Integer, ForeignKey('users.id'), primary_key=True),
    Column('following_id', Integer, ForeignKey('users.id'), primary_key=True)
)

class User(Base):
    __tablename__='users'
    id=Column('id',Integer,primary_key=True)
    username=Column('username',String,unique=True)
    password=Column('password',String)
    role_id=Column('role_id',Integer,ForeignKey('roles.id'))
    role=relationship('Role',back_populates='user')
    profile=relationship('Profile',back_populates='user')
    posts=relationship('Post',back_populates='user')
    following=relationship('User',secondary='follows',backref='follows',primaryjoin=id==follows.c.follower_id,secondaryjoin=id==follows.c.following_id)
    liked_posts=relationship('Post',back_populates='liked_by',secondary='likes')
    comments=relationship('Comment',back_populates='user')
    
class Profile(Base):
    __tablename__='profiles'    
    id=Column('id',Integer,primary_key=True)
    user_id=Column('user_id',Integer,ForeignKey('users.id'))
    image=Column('image',String)
    title=Column('title',String)
    bio=Column('bio',Text)
    created_at=Column('created_at',DATETIME)
    updated_at=Column('updated_at',DATETIME)
    user=relationship('User',back_populates='profile',uselist=False)
    
    
class Post(Base):
    __tablename__='posts'
    id=Column('id',Integer,primary_key=True)
    title=Column('title',String)
    image=Column('image',String)
    user_id=Column('user_id',Integer,ForeignKey('users.id'))
    description=Column('description',Text)
    created_at=Column('created_at',DATETIME)
    user=relationship('User',back_populates='posts')
    comments=relationship('Comment',back_populates='post')
    liked_by=relationship('User',secondary='likes',back_populates='liked_posts')
    
    
class Comment(Base):
    __tablename__='comments'
    id=Column('id',Integer,primary_key=True)
    user_id=Column('user_id',Integer,ForeignKey('users.id'))
    post_id=Column('post_id',Integer,ForeignKey('posts.id'))
    comments=Column('comments',Text)
    created_at=Column('created_at',DATETIME)
    post=relationship('Post',back_populates='comments')
    user=relationship('User',back_populates='comments')        
    


