import re


def parser(message):
    pattern = r"(Failed|Accepted) password for (?:invalid user )?(\S+) from (\d+\.\d+\.\d+\.\d+) port (\d+)"
    match = re.search(pattern, message)

    if match:
        event = {
            "status": match.group(1),
            "username": match.group(2),
            "ip": match.group(3),
            "port": int(match.group(4)),
        }
        return event

    return None


if __name__ == "__main__":

    messages = [
        "Failed password for stark from 192.0.2.10 port 35858 ssh2",
        "Accepted password for admin from 192.0.2.20 port 42100 ssh2",
        "Failed password for invalid user root from 192.0.2.30 port 54321 ssh2",
        "Connection closed by remote host",
    ]
    parsed_events = []

    for message in messages:
        event = parser(message)
        if event is not None:
            parsed_events.append(event)

    print(parsed_events)
