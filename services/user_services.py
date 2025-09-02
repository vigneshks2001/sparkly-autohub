from models.user_model import User
from utilities.database import Database
from utilities.cognito import Cognito
# from models.database_models import User
from utilities.logging_utill import LoggingUtil
import firebase_admin
from firebase_admin import credentials,auth
from utilities.secret_manager import SecretManager
log = LoggingUtil.get_logger(__name__)
SM = SecretManager()

# cred = SM.get_service_account_credentials()
cred = credentials.Certificate("D:/skullcrown-backend/sc-backend/constants/skullcrown-49e4b-firebase-adminsdk-1798f-97eb237966.json")

firebase_admin.initialize_app(cred)

def getUserId(encoded_jwt):
    try:
        decoded_token = auth.verify_id_token(encoded_jwt)
        uid = decoded_token['uid']
        print(uid)
        db = Database()
        session = db.get_session()
        user = session.query(User).filter(
            User.cognito_username == uid).first()
        if not user:
            raise Exception("User not found")
        result_dict = user.as_dict()
        user_id = result_dict['id']
        return user_id
    except ValueError as e:
        # Handle invalid token
        print("Invalid token:", e)
        return None
    except Exception as e:
        raise e
    
    
def verifyAndGetUId(encoded_jwt):
    try:
        decoded_token = auth.verify_id_token(encoded_jwt)
        uid = decoded_token['uid']
        db = Database()
        session = db.get_session()
        user = session.query(User).filter(
            User.cognito_username == uid).first()
        if user:
            return None
        return uid
    except ValueError as e:
        # Handle invalid token
        print("Invalid token:", e)
        return None
    except Exception as e:
        raise e