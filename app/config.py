# app/config.py
"""
Learn: Pathlib, YAML loading, env vars, dataclasses
"""
from pathlib import Path
from typing import Optional
import yaml
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

class Config:
    """Application configuration"""
    
    def __init__(self):
        # Load YAML config
        config_path = Path(__file__).parent.parent / "config.yaml"
        with open(config_path) as f:
            self._config = yaml.safe_load(f)
        
        # Environment variables (for secrets)
        self.environment = os.getenv("ENVIRONMENT", "development")
        self.api_key = os.getenv("API_KEY")
        
        # Paths (using Pathlib!)        
        self.storage_path = Path(self._config['storage']['path']) if Path.exists(Path(self._config['storage']['path'])) else Path.joinpath(Path(__file__).parent.parent, self._config['storage']['path'])
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        
    @property
    def app_name(self) -> str:
        return self._config['app']['name']
    
    @property
    def is_production(self) -> bool:
        return self.environment == "production"

    @property
    def app_version(self) -> str:
        return self._config['app']['version']

    @property
    def app_description(self) -> str:
        return self._config['app']['description']

    @property
    def server_host(self) -> str:
        return self._config['server']['host']

# Global config instance
config = Config()