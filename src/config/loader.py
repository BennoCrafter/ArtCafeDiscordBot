from dataclasses import fields
from pathlib import Path

import yaml

from src.config.channels import Channels
from src.config.config import Config
from src.config.roles import Roles
from src.logutil import init_logger

logger = init_logger("config")

DEFAULT_LANGUAGE = "de"


def _load_ids(section_class, name: str, data: dict):
    """Unset or invalid IDs become 0: it matches no channel or role, so only that feature is off."""
    section = data.get(name)
    if not isinstance(section, dict):
        section = {}

    ids = {}
    for field in fields(section_class):
        value = section.get(field.name)
        try:
            ids[field.name] = int(value)
        except (TypeError, ValueError):
            problem = "Missing" if value is None else "Invalid"
            logger.error(f"{problem} ID '{name}.{field.name}' in config.yaml. Features using it will not work.")
            ids[field.name] = 0
    return section_class(**ids)


def load_config(path: Path) -> Config:
    data = {}
    if path.exists():
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
        except (yaml.YAMLError, UnicodeDecodeError) as e:
            logger.error(f"{path} is not valid YAML, so all settings in it are ignored: {e}")
        if not isinstance(data, dict):
            data = {}
    else:
        logger.error(f"{path} not found. Copy default_config.yaml to {path} and fill in your IDs.")

    language = data.get("language")
    if not language:
        logger.warning(f"Missing 'language' in config.yaml. Using '{DEFAULT_LANGUAGE}'.")
        language = DEFAULT_LANGUAGE

    return Config(
        channels=_load_ids(Channels, "channels", data),
        roles=_load_ids(Roles, "roles", data),
        language=language,
    )
