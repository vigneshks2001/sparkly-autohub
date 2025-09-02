import json
from urllib.request import Request
from services.user_services import getUserId
from fastapi.responses import JSONResponse

headers = {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Credentials": "true",
    "Access-Control-Allow-Methods": "GET,HEAD,OPTIONS,POST,PUT",
    "Access-Control-Allow-Headers": "Access-Control-Allow-Headers, Origin,Accept, X-Requested-With, Content-Type, Access-Control-Request-Method, Access-Control-Request-Headers"
}

async def firebase_middleWare(request:Request,call_next):
    path = request.url.path
    
    private_prefix = ['/dev/table/vehicle','/dev/table/part']
    
    if any(path.startswith(prefix) for prefix in private_prefix):
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith("Bearer "):
            response = {
                'statusCode':401,
                "headers":headers,
                "body":json.dumps({"meassage": "Unauthorized: Missing token"})
            }
            return JSONResponse(status_code=401, headers=headers,content=response)
        
        token = auth_header.split(" ")[1]
        # print(token)
        try:
            user_id = getUserId(token)
            request.state.user_id = user_id
        except Exception as e:
            response = {
                'statusCode':401,
                "headers":headers,
                "body":json.dumps({"message": f"Auth failed: {str(e)}"})
            }
            return JSONResponse(status_code=401,headers=headers,content=response)
        
    response = await call_next(request)
    return response