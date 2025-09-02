from sqlalchemy import create_engine, inspect
from sqlalchemy.dialects.postgresql import psycopg2
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from utilities.secret_manager import SecretManager
from constant import constant as CONSTANT
from utilities.logging_utill import LoggingUtil
# import pyodbc
from urllib.parse import quote_plus

log = LoggingUtil.get_logger(__name__)


class Database:
    session = None

    @classmethod
    def init(cls):
        log.info("Initiated DB Class init")

    def get_session(cls):
        log.info("Initiated DB init")
        # db_string = get_db_string()
        db_string = 'postgresql://postgres:SparklyHyundai@dev-sparklydb.cr8yss8kskze.us-east-1.rds.amazonaws.com:5432/postgres'
        # db_string = 'postgresql://postgres:test@localhost:5000/postgres'
        Base = declarative_base()
        Session = sessionmaker()
        engine = create_engine(db_string)
        Base.metadata.create_all(bind=engine)
        Session.configure(bind=engine)
        cls.session = Session()
        log.info("DB Session is created and returned successfully")
        return cls.session

    def get_connection(cls):
        log.info("Initiated DB init")
        # db_string = get_db_string()
        db_string = 'postgresql://postgres:SparklyHyundai@dev-sparklydb.cr8yss8kskze.us-east-1.rds.amazonaws.com:5432/postgres'
        # db_string = 'postgresql://postgres:test@localhost:5000/postgres'
        Base = declarative_base()
        Session = sessionmaker()
        engine = create_engine(db_string)
        log.info("DB Connection is created and returned successfully")
        return engine

    def get_mssql_session(cls):
        log.info("Initiated MSSQL DB init")
        server = "103.38.50.67"
        port = "3141"
        user = "sparklysa"
        password = "Sparkly@Sa"
        database = "SPARKLY2526"
        db_string = f"mssql+pymssql://{user}:%s@{server}:{port}/{database}" % quote_plus(password)
        Base = declarative_base()
        Session = sessionmaker()
        params = quote_plus("Driver={ODBC Driver 17 for SQL Server};"
                            f"Server={server},{port};"
                            f"Database={database};"
                            f"UID={user};PWD={password}")

        # engine = create_engine("mssql+pyodbc:///?odbc_connect={}".format(params))
        engine = create_engine(db_string)
        Base.metadata.create_all(bind=engine)
        Session.configure(bind=engine)
        cls.session = Session()
        log.info("DB Session is created and returned successfully")
        return cls.session


def get_db_string():
    log.info("Initiated Db string generation")
    # SecretManger = SecretManager()
    db_config = SecretManager.get_connection_info()
    db_string = f"{CONSTANT.DB_DIALECT}://{db_config['username']}:{db_config['password']}@{db_config['host']}:{db_config['port']}/{db_config['db']}"
    log.info("Db string generated successfully")
    return db_string


