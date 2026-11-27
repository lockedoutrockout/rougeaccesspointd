"""
lib/logging.py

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
    def __init__(self, log_level, log_file):
        super().__init__(log_file, encoding="UTF-8")
        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
        self.setFormatter(formatter)
        self.setLevel(log_level)
        
    

def init_logger():
    """ Set up logging mechanism and return the logger
    """
    logging.setLoggerClass(Logger)
    logger = logging.getLogger(__name__)
