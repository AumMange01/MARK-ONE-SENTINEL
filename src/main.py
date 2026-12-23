from collector import collect_logs
from parser import parser
from detector import count_failed_attempts

logs = collect_logs()

parserd_events = []

for log in logs:
    output = parser(log["MESSAGE"])
    if output is not None:
        parserd_events.append(output)

failed_attempts = count_failed_attempts(parserd_events)
print(failed_attempts)
