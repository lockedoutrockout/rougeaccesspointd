"""
lib/configuration/exceptions.py

Custom exception definitions
"""

import warnings

class ConfigurationError(Exception):
    """ Parent for all configuration related exceptions
    """
    def __init__(self, msg):
        self.msg = msg
        super().__init__(self.msg)

class ComponentConfigGenerationError(ConfigurationError):
    """ Raised when errors occur during the process of generating component
    configuration files
    """
    def __init__(self, msg):
        super().__init__(msg)
