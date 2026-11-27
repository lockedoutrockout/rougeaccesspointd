"""
lib/networking/util.py

Various helper functions
"""

import subprocess
import ipaddress
from . import exceptions

def subnet_mask_to_cidr_notation(subnet_mask):
    """ Convert a subnet mask into CIDR notation
    """
    net = ipaddress.IPv4Network(f"0.0.0.0/{subnet_mask}")
    if str(net.netmask) != subnet_mask:
        raise exceptions.NetworkAddressConfigurationError(f"Invalid subnet mask: {subnet_mask}")
    return net.prefixlen

def system_command_runner(command, strict=False, logger=None):
    """ Generic system command runner function with logging and
    error handling
    """
    cmdstr = " ".join(command)
    if logger:
        logger.debug(f"Executing system command: {cmdstr}")
    try:
        cmdout = subprocess.run(command, check=True)
        return (True, cmdout.returncode)
    except subprocess.CalledProcessError as err_msg:
        msg = f"Command '{cmdstr}' returned a non-zero exit code: {err_msg.returncode}"
        if strict:
            if logger:
                logger.error(msg)
            raise Exception(msg)
        else:
            if logger:
                logger.warn(msg)
            return (False, err_msg.returncode)
        
        
        
