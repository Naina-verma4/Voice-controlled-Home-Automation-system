"""
Configuration file for Voice-Controlled Home Automation System
"""
import os

# App Configuration
APP_NAME = "Voice-Controlled Home Automation"
APP_VERSION = "1.0.0"

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
USERS_FILE = os.path.join(DATA_DIR, "users.json")
APPLIANCES_FILE = os.path.join(DATA_DIR, "appliances.json")

# Create data directory if it doesn't exist
os.makedirs(DATA_DIR, exist_ok=True)

# Appliance types
APPLIANCE_TYPES = {
    "light": {"name": "Light", "icon": "💡", "default_state": False},
    "fan": {"name": "Fan", "icon": "🌀", "default_state": False},
    "socket": {"name": "Socket", "icon": "🔌", "default_state": False},
}

# Voice command keywords
VOICE_COMMANDS = {
    "turn_on": ["turn on", "switch on", "enable", "activate", "start"],
    "turn_off": ["turn off", "switch off", "disable", "deactivate", "stop"],
    "toggle": ["toggle", "switch", "change"],
    "status": ["status", "state", "check", "what is"],
    "all": ["all", "everything", "all appliances"],
}

# Recognition settings
LANGUAGE = "en-US"
ENERGY_THRESHOLD = 4000
TIMEOUT = 5
PHRASE_TIME_LIMIT = 10



