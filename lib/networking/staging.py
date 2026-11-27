"""
lib/networking/staging.py

Contains methods for preforming system networking setup and teardown
related tasks
"""

import os
import sys
import subprocess
from . import [
    util,
    exceptions
]

def setup_system_networking(config, logger):
    """ Preforms all the necessary pre-launch configuration tasks to the system's
    networking stack
    """
    commands = []
    if config.getboolean("DEFAULT", "nm_compatability_mode"):
        commands.append(["nmcli", "device", "set", config['HARDWARE']['broadcast_iface'], "managed", "no"])

    for command in [
        ["ip", "link", "set", config['HARDWARE']['broadcast_iface'], "down"],
        ["ip", "addr", "flush", config['HARDWARE']['broadcast_iface']],
        ["ip", "addr", "add", f"{config['NETWORK']['network']}/{util.subnet_mask_to_cidr_notation(config['NETWORK']['subnet_mask'])}", "dev", config['HARDWARE']['broadcast_iface']],
        ["ip", "link", "set", config['HARDWARE']['broadcast_iface'], "up"],
        ["sysctl", "-w", "net.ipv4.ip_forward=1"],
        ["sysctl", "-w", "net.ipv6.conf.all.forwarding=1"],
        ["iptables", "-t", "nat", "-A", "POSTROUTING", "-o", config['HARDWARE']['forward_iface'], "-j", "MASQUERADE"]
    ]:
        commands.append(command)

    if config.getboolean("NETWORK", "forward_client_traffic"):
        for command in [
            ["iptables", "-A", "FORWARD", "-i", config['HARDWARE']['forward_iface'], "-o", config['HARDWARE']['broadcast_iface'], "-m", "state", "--state", "RELATED,ESTABLISHED", "-j", "ACCEPT"],
            ["iptables", "-A", "FORWARD", "-i", config['HARDWARE']['broadcast_iface'], "-o", config['HARDWARE']['forward_iface'], "-j", "ACCEPT"]
        ]:
            commands.append(command)

    retcodes = []
    for command in commands:
        try:
            s, r = util.system_command_runner(command, strict=False, logger=logger)
            retcodes.append(command, s, r)
        except Exception as err_msg:
            raise exceptions.NetworkingError(f"Failed to set up system networking configuration due to an unexpected error") from err_msg
    return retcodes

def teardown_system_networking(config, logger):
    """ Revert changes made to the system networking configuration
    """
    raise NotImplementedError
        
