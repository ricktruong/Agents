import sys
from pathlib import Path
from dynaconf import Dynaconf

settings = Dynaconf(
    # cConfiguration files
    settings_files=["config/.secrets.toml"]
)

def validate_settings():
    """Validate the settings"""
    required_settings = [
        "openai.api_key"
    ]
    
    missing_settings = []
    
    for setting_path in required_settings:
        
        # Get the value from the settings
        value = settings
        for key in setting_path.split("."):
            value = getattr(value, key)
            
        if not value:
            missing_settings.append(setting_path)
            
    if missing_settings:
        print(f"Missing required settings: {missing_settings}")
        sys.exit(1)
        