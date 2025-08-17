from fastapi import FastAPI,APIRouter,Depends 
import uvicorn 
from fastapi.middleware.cors import CORSMiddleware
from database import *

from router.users import users_router
from router.posts import post_router
from router.comments import comments_router
Base.metadata.create_all(bind=engine)

app=FastAPI()
origins=['*']
app.add_middleware(CORSMiddleware,
                   allow_origins=origins
                   ,allow_headers=['*'],
                   allow_methods=["*"],
                   allow_credentials=True
                   )

app.include_router(users_router)
app.include_router(post_router)
app.include_router(comments_router)


@app.get("/")
async def home():
    return {"welcome":'this is your social media app'}

if __name__=="__main__":
    uvicorn.run("main:app",reload=True,port=8000,host='127.0.0.1')