import sys, os, time, requests
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class AlertHandler(FileSystemEventHandler):
    def __init__(self, token, chat_id):
        self.token = token
        self.chat_id = chat_id

    def on_created(self, event):
        if not event.is_directory:
            filename = os.path.basename(event.src_path)
            msg = f"🟢 New file created: {filename}"
            self._send(msg)

    def _send(self, text):
        url = f"https://api.telegram.org/bot{self.token}/sendMessage"
        data = {"chat_id": self.chat_id, "text": text}
        try:
            requests.post(url, data=data, timeout=5)
        except Exception as e:
            print(f"🔴 Failed to send Telegram alert: {e}")

def main():
    if len(sys.argv) != 4:
        print("Usage: python tg_watchdog.py <path> <bot_token> <chat_id>")
        sys.exit(1)
    path, token, chat_id = sys.argv[1], sys.argv[2], sys.argv[3]
    if not os.path.isdir(path):
        print(f"❗ Path {path} is not a directory")
        sys.exit(1)

    event_handler = AlertHandler(token, chat_id)
    observer = Observer()
    observer.schedule(event_handler, path, recursive=False)
    observer.start()
    print(f"👀 Watching {path} – alerts will be sent to Telegram")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    main()
