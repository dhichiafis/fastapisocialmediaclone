from fastapi import APIRouter,Depends,status
from security import *
from database import * 
from sqlalchemy.orm import Session

from  models.model import *
from models.schemas import *


users_router=APIRouter(prefix='/users',tags=['users'])


@users_router.post('/new admin')
async def create_admin(req:UserAdmin,db:Session=Depends(connect)):
    role=db.query(Role).filter(Role.name=='admin').first()
    if not role:
        
        role=Role(name="admin")
        db.add(role)
        db.flush()
    is_admin=db.query(User).filter(User.role_id==role.id).first()
    if is_admin:
        raise HTTPException(detail='user admin already exist',
                            status_code=status.HTTP_403_FORBIDDEN)
    password=get_password_hash(req.password)
    is_admin=User(username=req.admin.username,password=password,role_id=role.id)
    db.add(is_admin)
    db.commit()
    db.refresh(is_admin)
    return {"message":'admin is created successfully'}

@users_router.post('/create/guest')
async def create_guest_user(req:UserCreate,db:Session=Depends(connect)):
    pass 

@users_router.post('/create/user')
async def create_user(req:NormalUserCreate,db:Session=Depends(connect)):
    role=Role(name='user')
    db.add(role)
    db.flush()
    user=db.query(User).filter(User.username==req.username).first()
    if user:
        raise HTTPException(detail='username already exist',status_code=403)
    password=get_password_hash(req.password)
    user=User(username=req.username,password=password,role_id=role.id)
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"message":'user created successfully'}
    
@users_router.post('/token')
async def login_for_access_token(
    form_data:OAuth2PasswordRequestForm=Depends(),
    db:Session=Depends(connect)
) -> Token:
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return Token(access_token=access_token, token_type="bearer")


@users_router.get("/all",response_model=list[UserBase])
async def get_all_users(db:Session=Depends(connect),user:User=Depends(RoleChecker('admin'))):
    return db.query(User).all()

@users_router.get('/{id}')
async def get_one_user(id:int,db:Session=Depends(connect)):
    return db.query(User).filter(User.id==id).first()



@users_router.get("/users/me/", response_model=UserBase)
async def read_users_me(
    current_user:User=Depends(get_current_active_user),
):
    return current_user