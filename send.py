"""Send one kitchen note using the same request as the iPhone Shortcut."""
import getpass
import json
import sys
from datetime import datetime
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo


def payload(sender, body, now):
    sender = sender.strip().lower()
    if sender in ("1", "2", "3", "4"):
        sender = "pigeon_" + sender
    if sender not in ("pigeon_1", "pigeon_2", "pigeon_3", "pigeon_4"):
        raise ValueError("Choose a profile from 1 to 4.")
    body = " ".join(body.split())
    if not 1 <= len(body) <= 80:
        raise ValueError("Use 1–80 characters for the note.")
    note = {"sender": sender, "body": body, "sent_at": now.strftime("%b %-d · %-I:%M %p")}
    return {"merge_strategy": "stream", "stream_limit": 8, "merge_variables": {"messages": [note]}}


def main():
    try:
        data = payload(input("Profile number (1–4): "), input("Note: "), datetime.now(ZoneInfo("America/New_York")))
        url = getpass.getpass("Private TRMNL webhook URL: ").strip()
        target = urlsplit(url)
        if target.scheme != "https" or target.hostname not in {"trmnl.com", "usetrmnl.com"} or not target.path.startswith("/api/custom_plugins/"):
            sys.exit("Expected a TRMNL custom plugin webhook URL.")
        request = Request(url, json.dumps(data, ensure_ascii=False).encode(), {"Content-Type": "application/json"})
        with urlopen(request, timeout=15) as response:
            result = json.load(response)
        if result.get("error") or result.get("success") is False:
            sys.exit("TRMNL rejected the note. Check plugin logs.")
        print("Pigeon dispatched! The screen updates separately.")
    except HTTPError as exc:
        sys.exit(f"TRMNL returned HTTP {exc.code}. Check plugin logs.")
    except (URLError, TimeoutError, json.JSONDecodeError):
        sys.exit("Delivery uncertain. Check the board before retrying.")
    except ValueError as exc:
        sys.exit(str(exc))


if __name__ == "__main__":
    main()
