def is_failed_login(line):
    keywords = ["Failed password", "authentication failure", "LOGIN FAILED"]
    return any(keyword in line for keyword in keywords)


def extract_ip(line):
    parts = line.split()
    for part in parts:
        if "." in part and part.count(".") == 3:
            return part
    return None


def parse_failed_logins(log_path):
    failed_ips = []

    with open(log_path, "r", encoding="utf-8") as f:
        for line in f:
            if is_failed_login(line):
                ip = extract_ip(line)
                if ip:
                    failed_ips.append(ip)

    return failed_ips