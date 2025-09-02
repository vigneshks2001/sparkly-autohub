from fastapi import APIRouter, Header, Query
from handlers.user_handler import get_user
router = APIRouter()

@router.get('/user')
def GetUserDetails(Authorization:str=Header(None)):
    token = Authorization.split(' ')[1]
    return get_user(token)