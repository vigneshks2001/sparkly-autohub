import logging


class LoggingUtil:
    logger = None

    @classmethod
    def get_logger(cls, name: str):
        cls.logger = logging.getLogger(name)
        logging.basicConfig(format="[%(levelname)s] [%(filename)s:%(lineno)s - %(funcName)s() ] %(message)s")
        cls.logger.setLevel(logging.DEBUG)
        return cls.logger