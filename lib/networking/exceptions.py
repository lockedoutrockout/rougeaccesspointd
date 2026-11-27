"""
lib/networking/exceptions.py

Custom exception definitions
"""

import warnings

class NetworkingError(Exception):
    """ Parent for all networking related exceptions
    """
    def __init__(self, msg):
        self.msg = msg
        super().__init__(self.msg)

class NetworkAddressConfigurationError(NetworkingError):
    """ Raised when bad values are passed to network/address definition related
    settings, like the subnet mask or gateway IP, etc.
    """
    def __init__(self, msg):
        super().__init__(msg)
