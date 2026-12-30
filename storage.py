import json
from pathlib import Path

FILE_PATH = Path("data/conversations.json")


def load_conversations():
    try:
        with FILE_PATH.open("r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        return []


def save_conversation(conversations):
    FILE_PATH.parent.mkdir(parents=True, exist_ok=True)

    with FILE_PATH.open("w", encoding="utf-8") as file:
        json.dump(conversations, file, indent=4)


def add_conversation(role, message):
    conversations = load_conversations()

    conversations.append({"role": role, "message": message})
    save_conversation(conversations)
