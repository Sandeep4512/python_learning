
# from cpu_use.cpu_monitor import monitor_system

# monitor_system()



import sys
from pathlib import Path

# Get project root directory
project_root = Path(__file__).resolve().parent.parent

# Add project root to Python import path
sys.path.insert(0, str(project_root))

# Import function from another folder
from cpu_use.cpu_monitor import monitor_system

# Execute function
monitor_system()