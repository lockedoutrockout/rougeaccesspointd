"""
lib/configuration/configuration.py

Module implementing configuration profile functionality
"""

import os
import sys
import configparser
from . import exceptions

class ConfigurationDataHandler(object):
    """ Handles configuration data and profiles
    """
    def __init__(self, config_file, config_profile=None):
        self.config_file = config_file
        self.config_profile = config_profile
        if not self.config_profile:
            c = configparser.ConfigParser()
            c.read(self.config_file)
            self.config_profile = c["DEFAULT"]["profile"]
        self.data = configparser.ConfigParser()
        self.data.read([self.config_file, self.config_profile])

    def __getitem__(self, key):
        return self.data[key]

    def __setitem__(self, key, value):
        self.data[key] = value

    def __getattr__(self, name):
        return getattr(self.data, name)

    def __iter__(self):
        return iter(self.data)

    def generate_component_config(self, component, outfile):
        """ Generate a component configuration file from the object's main configuration
        data store, then write it to the specified location
        """
        if component == "aphostd":
            import aphostd as comp
        elif component == "dhcpserverd":
            import dhcpserverd as comp
        elif component == "dnsserverd":
            import dnsserverd as comp
        else:
            raise exceptions.ComponentConfigGenerationError(f"Invalid component: {component}")
        template = comp.CONFIGURATION_FILE_TEMPLATE
        del comp

        c = {}
        for section in template:
            c[section] = {}
            for setting in template[section]:
                try:
                    c[section][setting] = self.data[section][setting]
                except Exception as err_msg:
                    raise exceptions.ComponentConfigGenerationError(f"Encountered an exception while extracting value for template setting '{setting}' (section '{section}') from object's configuration data store") from err_msg  
                    
        try:
            cc = configparser.ConfigParser()
            cc.read_dict(c)
            with open(outfile, "w") as fd:
                cc.write(fd)
        except Exception as err_msg:
            raise exceptions.ComponentConfigGenerationError(f"Encountered an exception writing generated configuration file to disk! Output filepath: {outfile}") from err_msg
        return None
            
    def load_profile(self, config_profile):
        """ Load a configuration profile and update the main configuration data store with it,
        then use those values to update the applicable DBus properties
        """
        raise NotImplementedError

    def save_profile(self, config_profile):
        """ Update the main configuration data store from the current applicable DBus property values
        then use those values to create or overwrite the specified profile
        """
        raise NotImplementedError
