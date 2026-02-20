import config
from parser import parse_failed_logins

def detect_bruteforce():
    logs = parse_failed_logins(config.LOG_FILE)

    counter = {}

    for ip in logs:
        counter[ip] = counter.get(ip, 0) + 1

    suspects = {}

    for ip, count in counter.items():
        if count >= config.FAILED_THRESHOLD:
            suspects[ip] = count

    return suspects