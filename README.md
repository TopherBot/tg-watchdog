# tg-watchdog

A tiny Python utility that watches a directory for new files and sends a Telegram message alert.

## Features

- Monitors a folder in real‑time using **watchdog**.
- Sends instant Telegram alerts via Bot API.
- Zero‑config defaults, quick start.

## Requirements

- Python ≥3.8
- `watchdog` and `requests` packages
- Telegram bot token and chat ID.

## Installation

```bash
pip install watchdog requests
```

## Usage

```bash
python tg_watchdog.py /path/to/watch YOUR_BOT_TOKEN CHAT_ID
```

## How it works

The script uses `watchdog.observers.Observer` to watch the directory and triggers a POST request to the Telegram Bot API whenever a new file is created.

## License

MIT
