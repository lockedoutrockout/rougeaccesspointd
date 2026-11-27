#!/usr/bin/env python3

"""
rougeaccesspointd.py

Rouge access point daemon
"""

import os
import sys
import getopt
from lib import log
from lib.configuration import (
    configuration,
    exceptions as cfexceptions
)
from lib.networking import (
    staging,
    exceptions as nwexceptions
)

def main(debug, config_file, profile):
    """ Main function. Contains program initialization sequence, core
    program logic, top level error handling, and program termination sequence
    """
    def init_seq(config_file, profile):
        """ Program initialization sequence. Readies the internals
        """
        # 1. Parse config file and profile data
        config = configuration.ConfigurationDataHandler(
            config_file,
            config_profile=profile
        )
        # 2. Initialize the primary logger instance
        logger = log.init_logger(
            config.getint("LOGGING", "log_level"),
            config["LOGGING"]["log_file"]
        )
        # 3. Prep component daemons for start and generate their configuration files
        
        # 4. Prime system networking configuration
        try:
            retcodes = staging.setup_system_networking(config, logger)
        except nwexceptions.NetworkingError as err_msg:
            logger.fatal(f"A fatal error has occurred while trying to set up the system's networking configuration")
            raise Exception(f"Fatal! Cannot set up system networking!") from err_msg
        # 5. Start the component daemons (this just STARTS them, it does NOT bring the AP up!!!)

        # 6. Bring up the daemon's DBus interface
        

# Begin execution
if __name__ == "__main__":
    try:
        opts, args = getopt.getopt(
            sys.argv[1:],
            "hvdc:p:",
            [
                "help",
                "version",
                "debug",
                "config=",
                "profile="
            ]
        )
    except getopt.GetoptError as err_msg:
        raise err_msg

    debug = False
    config_file = "config/rougeaccesspointd.ini"
    profile = None

    for opt, arg in opts:
        if opt in ("-h", "--help"):
            print(f"USAGE:")
            print(f"\t{sys.argv[0]} [-h] [-v] [-d] [-c CONFIG_FILE] [-p PROFILE]")
            sys.exit(0)
        elif opt in ("-v", "--version"):
            print(f"rougeaccesspointd (v0.1)")
            print(f"By Brandon Hammond <lockedoutrockout@gmail.com>")
            sys.exit(0)
        elif opt in ("-d", "--debug"):
            debug = True
        elif opt in ("-c", "--config"):
            config_file = arg
        elif opt in ("-p", "--profile"):
            profile = arg

    main(debug, config_file, profile)
