import cognitojwt

from constant import constant as CONSTANT
from utilities.logging_utill import LoggingUtil

log = LoggingUtil.get_logger(__name__)


class Cognito:
    id_token = None

    @classmethod
    def decode_token(cls, token: str):
        try:
            cls.id_token = cognitojwt.decode(
                token,
                CONSTANT.COGNITO_REGION_NAME,
                CONSTANT.COGNITO_USER_POOL_ID,
                testmode=True  # Disable token expiration check for testing purposes
            )
            return cls.id_token
        except Exception as err:
            raise err