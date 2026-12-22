import subprocess
import json


def collect_logs(limit=20):
    command = ["journalctl", "-u", "ssh", "-n", str(limit), "-o", "json", "--no-pager"]

    result = subprocess.run(command, capture_output=True, text=True, check=True)

    events = []

    for line in result.stdout.splitlines():
        event = json.loads(line)
        events.append(event)

    return events


if __name__ == "__main__":
    logs = collect_logs()

    for log in logs:
        print(log["MESSAGE"])
