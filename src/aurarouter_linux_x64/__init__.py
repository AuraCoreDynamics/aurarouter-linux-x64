\"\"\"AuraRouter Linux x64 Backend Package\"\"\"

import os
import sys
import platform
from pathlib import Path
from .logging import get_logger

logger = get_logger()

def get_bin_dir() -> Path:
    \"\"\"Return the absolute path to the bundled binaries directory for the current platform.\"\"\"
    machine = platform.machine().lower()
    
    if sys.platform == \"linux\" and machine == \"x86_64\":
        plat = \"linux-x64\"
    else:
        raise RuntimeError(f\"Unsupported platform for this backend package: {sys.platform}/{machine}\")
        
    return Path(__file__).parent / \"bin\" / plat

def setup_runtime_environment():
    \"\"\"Configure the environment (like LD_LIBRARY_PATH) if necessary.\"\"\"
    try:
        bin_dir = get_bin_dir()
        # For Linux, we don't usually need to modify LD_LIBRARY_PATH at runtime 
        # for subprocesses if we use absolute paths to the binaries, 
        # but we add it to the path for consistency.
        logger.debug(f\"Adding bin directory to search path: {bin_dir}\")
        os.environ[\"PATH\"] = str(bin_dir) + os.pathsep + os.environ.get(\"PATH\", \"\")
    except Exception as e:
        logger.error(f\"Failed to setup runtime environment: {e}\")
