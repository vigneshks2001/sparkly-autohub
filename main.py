import json
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import search_router, user_router
from fastapi.responses import JSONResponse
from authetication.auth import firebase_middleWare
app = FastAPI()

headers = {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Credentials": 'true',
    "Access-Control-Allow-Methods": "GET,HEAD,OPTIONS,POST,PUT",
    "Access-Control-Allow-Headers": "Access-Control-Allow-Headers, Origin,Accept, X-Requested-With, Content-Type, Access-Control-Request-Method, Access-Control-Request-Headers"
}

app.middleware('http')(firebase_middleWare)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],
)

@app.get('/')
def check_fast_api_connection():
    response = {
        "statusCode": 200,
        "headers": headers,
        "body": json.dumps("Fast api Connected Successfully")
    }
    return JSONResponse(status_code=200,headers=headers,content=response)


app.include_router(search_router.router,prefix='/dev')
app.include_router(user_router.router,prefix='/dev')
