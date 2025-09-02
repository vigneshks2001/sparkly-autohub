import datetime
import json
import traceback
from fastapi.responses import JSONResponse
from models.user_model import User
from services.user_services import getUserId, verifyAndGetUId
from utilities.database import Database
import logging
log = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


headers = {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Credentials": "true",
    "Access-Control-Allow-Methods": "GET,HEAD,OPTIONS,POST,PUT",
    "Access-Control-Allow-Headers": "Access-Control-Allow-Headers, Origin,Accept, X-Requested-With, Content-Type, Access-Control-Request-Method, Access-Control-Request-Headers"
}


def create_user(payload,token):
    db = Database()
    session = db.get_session()
    try:
        body = payload
        token = token
        user_id = verifyAndGetUId(token)
        if user_id:
            user = User(
                cognito_username=user_id,
                first_name=body.first_name,
                last_name=body.last_name,
                full_name=body.full_name,
                email=body.email,
                phone=body.phone,
                type=body.type,
            )
            session.add(user)
            session.commit()
            session.flush()
            user_id = user.id
            log.info(f"Created User {user_id}")
            response = {
                "statusCode": 201,
                "headers": headers,
                "message": f"Successfully Completed"
            }
            log.info(f"Successfully returned data for createUser API Call")
            return JSONResponse(status_code=201,headers=headers,content=response)

    except Exception as e:
        session.rollback()
        exception = {'err_message': str(e), 'type': type(e).__name__,
                     'stackTrace': str(traceback.format_exc()).replace('\n', ' ')}
        response = {
            "statusCode": 500,
            "headers":headers,
            "body": json.dumps(exception)
        }
        log.error('Exception occurred: ' + json.dumps(exception).replace('"', '').replace('\\', ''))
        return JSONResponse(status_code=500,headers=headers,content=response)
    finally:
        session.close()
    
    
def get_user(token):
    db = Database()
    session = db.get_session()
    try:
        token = token
        user_id = getUserId(token)
        print(user_id)
        user = session.query(User).filter(User.id == user_id).one_or_none()
        # address = session.query(Address).filter(Address.user_id == user_id)
        if not user:
            response = {
                "statusCode": 404,
                "headers": headers,
                "message": f"User with userId {user_id} not found"
            }
            log.info(f"User with userId {user_id} not found")
            return JSONResponse(status_code=404,headers=headers,content=response)

        user_data = {
            "first_name": user.first_name,
            "last_name": user.last_name,
            "full_name": user.full_name,
            "email": user.email,
            "phone": user.phone
        }
        
        # if address:
        #     user_data['address'] = [add_item.as_dict() for add_item in address]
        # else:
        #     user_data['address'] = []
            
        # log.info(f"Retrieved UserID {user_id}")
        response = {
            "statusCode": 200,
            "headers": headers,
            "body": json.dumps(user_data,default=str)
        }
        log.info(f"Successfully returned data for getUser API Call")
        return JSONResponse(status_code=200,headers=headers,content=response)

    except Exception as e:
        session.rollback()
        log.error(f"Error in getUser: {str(e)}")
        response = {
            "statusCode": 500,
            "headers": headers,
            "message": "An error occurred while retrieving the user"
        }
        return JSONResponse(status_code=500,headers=headers,content=response)
    finally:
        session.close()
    
    
def update_user(payload,token):
    db = Database()
    session = db.get_session()
    try:
        body = payload
        token = token

        user_id = getUserId(token)

        user = session.query(User).filter(User.id == user_id).one_or_none()
        if not user:
            response = {
                "statusCode": 404,
                "headers":headers,
                "body": "User not found"
            }
            return JSONResponse(status_code=404,headers=headers,content=response)

        # Dynamically update fields provided in the body, excluding 'cognito_username' and 'user_id'
        for key, value in body.items():
            if value is not None and hasattr(user, key) and key not in ['id', 'cognito_username', 'user_id', 'created_at']:
                setattr(user, key, value)

        user.modified_at = datetime.datetime.utcnow()

        session.commit()
        session.flush()
        log.info(f"Updated UserID {user_id}")

        response = {
            "statusCode": 200,
            "headers": headers,
            "message": f"Successfully updated user with userId : {user_id}"
        }
        log.info(f"Successfully returned data for updateUser API Call")
        return JSONResponse(status_code=200,headers=headers,content=response)

    except Exception as e:
        session.rollback()
        exception = {'err_message': str(e), 'type': type(e).__name__,
                     'stackTrace': str(traceback.format_exc()).replace('\n', ' ')}
        response = {
            "statusCode": 500,
            "headers":headers,
            "body": json.dumps(exception)
        }
        log.error('Exception occurred: ' + json.dumps(exception).replace('"', '').replace('\\', ''))
        return JSONResponse(status_code=500,headers=headers,content=response)
    finally:
        session.close()