import re

message = "Failed password for stark from 10.150.245.25 port 35858 ssh2"

pattern = (
    r"(Failed|Accepted) password for (?:invalid user )?(.+?) from (\S+) port (\d+)"
)

match = re.search(pattern, message)

if match:
    print(match.group(1))
    print(match.group(2))
    print(match.group(3))
    print(match.group(4))
