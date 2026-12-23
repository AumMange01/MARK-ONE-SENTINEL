logs = [
    {"status": "Failed", "ip": "192.0.2.10"},
    {"status": "Accepted", "ip": "192.0.2.20"},
    {"status": "Failed", "ip": "192.0.2.10"},
    {"status": "Failed", "ip": "192.0.2.30"},
    {"status": "Failed", "ip": "192.0.2.10"},
]


def count_failed_attempts(logs):
    failed_attempts = {}

    for log in logs:
        if log["status"] == "Failed":
            ip = log["ip"]
            if ip in failed_attempts:
                failed_attempts[ip] = failed_attempts[ip] + 1
            else:
                failed_attempts[ip] = 1

    return failed_attempts
