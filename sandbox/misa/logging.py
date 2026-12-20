import logging

class Logger:
    _LOGGERS = {}
    
    @classmethod
    def create(cls, name=None):
        # Creates a logger named after the current module (e.g., 'utils.database')
        logger = logging.getLogger("misa")
        logger.setLevel(logging.DEBUG)

        # Create handlers (where the logs go)
        console_handler = logging.StreamHandler()
        file_handler = logging.FileHandler("misa.log", encoding="utf-8")

        # Create a formatter (how the logs look) and attach it to handlers
        formatter = logging.Formatter("%(asctime)s | %(name)s | %(levelname)s | %(message)s")
        console_handler.setFormatter(formatter)
        file_handler.setFormatter(formatter)

        # Add handlers to the logger
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)
        
        return logger
    
    @classmethod
    def get(cls, name=None):
        if name not in cls._LOGGERS:
            cls._LOGGERS[name] = cls.create(name)
        return cls._LOGGERS[name]
    