import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LOG_FILE = os.path.join(BASE_DIR, "logs", "auth.log")
REPORT_FILE = os.path.join(BASE_DIR, "reports", "report.txt")


FAILED_THRESHOLD = 5     
TIME_WINDOW = 60          