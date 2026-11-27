"""
lib/log.py

Contains the daemon's logging mechanisms
"""

import os
import sys
import logging

class Logger(logging.Logger):
    """ Root logger object
    """
    def __init__(self, name, log_level=None, log_file=None):
        super().__init__(name)
        if log_level == -1:
            log_level = logging.DEBUG
        elif log_level == 0:
            log_level = logging.INFO
        elif log_level == 1:
            log_level = logging.ERROR
        else:
            raise Exception(f"Invalid log level specified in configuration file: {log_level}")
        self.setLevel(log_level)
        self.propagate = False
        
        console_handler = ConsoleHandler(log_level=log_level)
        self.addHandler(console_handler)
        log_file_handler = LogFileHandler(log_level=log_level, log_file=log_file)
        self.addHandler(log_file_handler)

class ConsoleHandler(logging.StreamHandler):
    """ Log handler for console messages
    """
    def __init__(self, log_level=None):
        super().__init__()
        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
        self.setFormatter(formatter)
        self.setLevel(log_level)

class LogFileHandler(logging.FileHandler):
    """ Log handler for log file messages
    """
    def __init__(self, log_level=None, log_file=None):
        super().__init__(log_file, encoding="UTF-8")
        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
        self.setFormatter(formatter)
        self.setLevel(log_level)
        
    

def init_logger(log_level, log_file):
    """ Set up logging mechanism and return the logger
    """
    class ActiveLogger(Logger):
        """ A logging.getLogger() compatible wrapper over the modified Logger class for
        compatibilities sake
        """
        def __init__(self, name, level=logging.NOTSET):
            super().__init__(name, log_level=log_level, log_file=log_file)
            
    logging.setLoggerClass(ActiveLogger)
    logger = logging.getLogger(__name__)
    logging.setLoggerClass(logging.Logger)

    return logger
