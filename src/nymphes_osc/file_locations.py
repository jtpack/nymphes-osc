import platform
from pathlib import Path
import os


# Determine the root directory for data files (config files, logs, etc)
def get_data_files_directory_path():
    # Allow an environment variable to override the default location.
    # This is primarily for use when running on Akai MPC standalone
    # hardware.
    #
    data_dir = os.environ.get('NYMPHES_OSC_DATA_DIR')
    if data_dir:
        return Path(data_dir).expanduser()

    os_name = platform.system()

    if os_name == 'Darwin':
        #
        # On macOS we use ~/Library/Application Support/nymphes-osc/
        #
        return Path(os.path.expanduser('~')) / 'Library/Application Support/nymphes-osc'

    else:
        #
        # On all other systems, we use a folder in the user's home folder
        #
        return Path(os.path.expanduser('~')) / 'nymphes-osc data/'
