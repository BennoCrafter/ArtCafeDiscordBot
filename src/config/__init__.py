from pathlib import Path

from src.config.config import Config
from src.config.loader import load_config

CONFIG: Config = load_config(Path("config.yaml"))
