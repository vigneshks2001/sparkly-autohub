import boto3
import json
from firebase_admin import credentials
from constant import constant as CONSTANT
from utilities.logging_utill import LoggingUtil

log = LoggingUtil.get_logger(__name__)


class SecretManager:
    secret = None
    credentials = None
    @classmethod
    def get_connection_info(cls):
        log.info("Initiating get_connection_info")
        try:
            secrets_client = boto3.client("secretsmanager", region_name=CONSTANT.REGION_NAME)
            log.info("Initiated Secret client")
            get_secret_value_response = secrets_client.get_secret_value(
                SecretId=CONSTANT.SECRET_NAME
            )
            secret = get_secret_value_response['SecretString']
            cls.secret = json.loads(secret)
            log.info("Fetched and returned Connection info successfully")
            return cls.secret
        except Exception as err:
            raise err
        
    @classmethod
    def get_service_account_credentials(cls):
        # Create a Secrets Manager client
        session = boto3.session.Session()
        client = session.client(service_name='secretsmanager', region_name=CONSTANT.REGION_NAME)

        try:
            # Get the secret value
            get_secret_value_response = client.get_secret_value(SecretId=CONSTANT.FIREBASE_SECRET_NAME)

            # Decrypts secret using the associated KMS CMK
            secret = get_secret_value_response['SecretString']

            # Load the secret as a dictionary (service account JSON)
            service_account_info = json.loads(secret)
            # print(json.dumps(service_account_info))

            # Create credentials using the service account info
            cls.credentials = credentials.Certificate(service_account_info)

            return cls.credentials

        except Exception as e:
            print(f"Error retrieving secret: {str(e)}")
            return None
