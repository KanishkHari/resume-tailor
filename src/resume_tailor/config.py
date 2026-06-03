# src/resume_tailor/config.py
import json
from pathlib import Path

CONFIG_PATH = Path.home() / ".resume_tailor_config.json"
DEFAULT_MODEL = "llama3"


def load_config() -> dict:
    if CONFIG_PATH.exists():
        return json.loads(CONFIG_PATH.read_text())
    return {"model": DEFAULT_MODEL}


def save_config(config: dict):
    CONFIG_PATH.write_text(json.dumps(config, indent=2))


def get_model() -> str:
    return load_config().get("model", DEFAULT_MODEL)


def set_model(model: str):
    config = load_config()
    config["model"] = model
    save_config(config)