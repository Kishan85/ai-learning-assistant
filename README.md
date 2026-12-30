# AI Learning Assistant

A command-line AI learning assistant built with Python. The app accepts a user question, generates a reply, stores the conversation, and writes activity to a log file.

## Features

- Interactive CLI chat loop
- Async AI response simulation
- Conversation history saved in `data/conversations.json`
- Logging for user messages, AI replies, and errors
- Empty-message validation

## Tech stack

- Python 3.14
- Standard library only (`asyncio`, `json`, `logging`, `pathlib`)

## Project structure

```text
ai-learning-assistant/
├── main.py                 # CLI entry point
├── conversation.py         # Conversation manager
├── storage.py              # JSON conversation storage
├── logger.py               # Application logger
├── services/
│   ├── __init__.py
│   └── ai_service.py       # Simulated AI response service
├── data/
│   └── conversations.json  # Saved chat history
├── README.md               # Project and Git details
├── DEVELOPERS.md           # Developer details
├── requirements.txt        # Dependency list
├── .gitignore              # Files Git should ignore
└── .gitattributes
```

## Setup

1. Clone the repository:

```bash
git clone https://github.com/Kishan85/ai-learning-assistant.git
cd ai-learning-assistant
```

2. Create and activate a virtual environment (optional):

```bash
python -m venv .venv
.venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the app:

```bash
python main.py
```

Type `exit`, `quit`, or `bye` to close the assistant.

## Git details

| Item | Value |
| --- | --- |
| Repository name | `ai-learning-assistant` |
| Default branch | `main` |
| Remote | `origin` |
| Remote URL | `https://github.com/Kishan85/ai-learning-assistant.git` |
| Initial commit | `58692c3` |

### First-time Git commands

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/Kishan85/ai-learning-assistant.git
git push -u origin main
```

### Daily Git workflow

```bash
git status
git add .
git commit -m "Describe the change"
git push origin main
git pull origin main
```

### Files Git should ignore

`.gitignore` keeps generated files out of the repository, including:

- `__pycache__/` and `.pyc` files
- virtual environments
- `app.log`
- local editor and OS files

## Developers

Developer names, GitHub profiles, and roles are listed in [DEVELOPERS.md](DEVELOPERS.md).

- **Kishan Tripathi** — [Kishan85](https://github.com/Kishan85)
- **Quaere** — [quaeresocial](https://github.com/quaeresocial)

## License

This project is for learning and local development.
